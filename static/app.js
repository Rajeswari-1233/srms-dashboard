
async function fetchStudents(){
  const res = await fetch('/api/students');
  const data = await res.json();
  const tbody = document.querySelector('#studentsTable tbody');
  tbody.innerHTML = '';
  let rank = 1;
  data.forEach(s => {
    const tr = document.createElement('tr');
    tr.innerHTML = `<td>${rank++}</td><td>${s.roll}</td><td>${s.name}</td><td>${s.marks}</td>`;
    tbody.appendChild(tr);
  });
}

document.addEventListener('DOMContentLoaded', () => {
  const addForm = document.getElementById('addForm');
  const addMsg = document.getElementById('addMsg');
  const searchForm = document.getElementById('searchForm');
  const searchResult = document.getElementById('searchResult');
  const refreshBtn = document.getElementById('refreshBtn');

  fetchStudents();

  addForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const form = new FormData(addForm);
    const payload = {
      roll: form.get('roll'),
      name: form.get('name'),
      marks: form.get('marks')
    };
    const res = await fetch('/api/students', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const out = await res.json();
    if(out.ok){
      addMsg.textContent = 'Student added!';
      addMsg.classList.remove('error');
      addForm.reset();
      fetchStudents();
    }else{
      addMsg.textContent = out.error || 'Failed';
      addMsg.classList.add('error');
    }
  });

  searchForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    const form = new FormData(searchForm);
    const roll = form.get('roll');
    const res = await fetch(`/api/search/${roll}`);
    const out = await res.json();
    if(out.ok){
      const s = out.student;
      searchResult.textContent = `Found → Roll: ${s.roll} | Name: ${s.name} | Marks: ${s.marks}`;
    }else{
      searchResult.textContent = 'Not found';
    }
  });

  refreshBtn.addEventListener('click', fetchStudents);
});
