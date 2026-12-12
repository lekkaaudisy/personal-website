// Career facts come from content-source/Lekka-Audisy-Ramadhana-CV.pdf and from Lekka's revision list of 2026-12-12
// (stats, the three-entity consolidation, payroll headcount, stacked roles, earlier roles).
// Do not add claims (prices, client names, metrics) that are not in the CV or confirmed by Lekka.

export const person = {
  name: 'Lekka Audisy Ramadhana',
  shortName: 'Lekka Audisy',
  initials: 'LA',
  role: 'Finance & Accounting Professional',
  location: 'Kuningan, West Java, Indonesia',
  timezone: 'Asia/Jakarta',
  timezoneLabel: 'WIB, UTC+7',
  email: 'lekka@lekkaaudisy.com',
  phoneDisplay: '+62 813-1356-0791',
  whatsapp:
    'https://wa.me/6281313560791?text=' +
    encodeURIComponent("Hi Lekka, I found your website and I'd like to ask about your accounting services."),
  linkedin: 'https://www.linkedin.com/in/lekkaaudisy',
  linkedinDisplay: 'in/lekkaaudisy',
  cv: '/Lekka-Audisy-Ramadhana-CV.pdf',
  // Add a square headshot at public/lekka.jpg and set this to '/lekka.jpg'.
  photo: null as string | null,
};

// Used by the printable CV page (/cv). Wording from the CV.
export const cvHeadline = 'Finance & Accounting Professional | Month-End Close · Financial Reporting · Tax Compliance';
export const cvProfile =
  'Finance and accounting professional with 6+ years across F&B, distribution and manufacturing, including a Financial Controller role. Experienced in month-end close, consolidated reporting, tax compliance and audit coordination, with a track record of automating routine accounting work in Excel and Python.';
export const cvTools = ['Xero', 'Accurate', 'Zahir', 'Microsoft Excel (advanced)', 'Python', 'Power BI'];

export const tools = [
  { name: 'Xero', note: 'Certified Associate' },
  { name: 'Zahir', note: 'Certified User' },
  { name: 'Accurate', note: null },
  { name: 'Excel', note: 'Advanced' },
  { name: 'Python', note: null },
  { name: 'Power BI', note: null },
];

export const services = [
  {
    id: 'bookkeeping',
    title: 'Bookkeeping',
    summary: 'Your transactions recorded, categorised and reconciled every month, so the books are always up to date.',
    items: ['Recording sales, purchases and expenses', 'Monthly bank reconciliation', 'Payroll administration'],
  },
  {
    id: 'tax',
    title: 'Tax',
    summary: 'Tax worked out from clean records and filed on time, with everything kept ready if questions come.',
    items: ['VAT (PPN) reporting', 'Monthly and annual tax compliance', 'Records organised for audits'],
    note: 'Formal tax representation is handled with a partner firm.',
  },
  {
    id: 'reporting',
    title: 'Financial reporting',
    summary: 'Clear monthly reports that show how the business is really doing, explained in plain language.',
    items: ['Profit and loss, balance sheet, cash flow', 'Consolidation across outlets or companies', 'Audit preparation and coordination'],
  },
  {
    id: 'advisory',
    title: 'Budgeting & advisory',
    summary: 'Budgets, forecasts and cost reviews that help you decide where the money should go next.',
    items: ['Budgets and forecasts', 'Cost review by outlet or product', 'Dashboards in Power BI or Excel'],
  },
];

export const steps = [
  {
    title: 'Collect',
    body: 'Point-of-sale exports, bank statements and purchase records come in as they are. No retyping.',
  },
  {
    title: 'Automate',
    body: 'Python scripts and Excel tools turn them into journals and matched reconciliations, the same way every time.',
  },
  {
    title: 'Review and close',
    body: 'I check every exception, post the adjustments that need judgement, and close the month.',
  },
];

export const work = [
  {
    title: 'POS-to-journal automation',
    body: 'Sales journals for several F&B outlets are generated from point-of-sale exports with Python, instead of being entered by hand from daily sales recaps.',
    where: 'F&B group, Kuningan',
    when: '2026',
    tools: ['Python', 'Excel'],
  },
  {
    title: 'Multi-outlet purchasing tools',
    body: 'Excel tools for handling purchasing across multiple outlets in one place.',
    where: 'F&B group, Kuningan',
    when: '2026',
    tools: ['Excel'],
  },
  {
    title: 'Consolidation and month-end close',
    body: 'Consolidated financial statements for three entities, a manufacturer and two distributors, and the full month-end close, including payables, receivables, VAT (PPN) reporting and audit coordination.',
    where: 'PT Solusi Fajar Distrindo, Bekasi',
    when: '2024 – 2026',
    tools: ['Consolidation', 'PPN'],
  },
  {
    title: 'Budget review',
    body: 'Supported budgeting and review work that contributed to a 7% budget efficiency in 2021.',
    where: 'Financial Accountant role, Kuningan',
    when: '2021',
    tools: ['Zahir', 'Excel'],
  },
];

export type Role = { title: string; start: string; end: string; points: string[] };
export type Job = { company: string; detail: string; start: string; end: string; roles: Role[] };

export const experience: Job[] = [
  {
    company: 'PT Kuningan Shoping Forest',
    detail: 'F&B group, Kuningan',
    start: 'Jul 2026',
    end: 'Present',
    roles: [
      {
        title: 'Finance & Accounting Staff',
        start: 'Jul 2026',
        end: 'Present',
        points: [
          'Lead month-end closing across multiple F&B outlets, including accruals, revenue sharing and intercompany allocations.',
          'Close the monthly books within one working day of receiving stock-count results from operations.',
          'Reconcile 10 outlet bank accounts and run payroll for about 100 employees.',
          'Automated sales journals from POS exports with Python and built Excel tools for multi-outlet purchasing.',
        ],
      },
    ],
  },
  {
    company: 'PT Solusi Fajar Distrindo',
    detail: 'Bekasi',
    start: 'Jan 2024',
    end: 'Mar 2026',
    roles: [
      {
        title: 'Financial Controller',
        start: 'Sep 2025',
        end: 'Mar 2026',
        points: [
          'Led consolidated financial statements for three entities: a manufacturer and two distributors (Bekasi and Tasikmalaya).',
          'Owned the month-end close end to end: close calendar, journals, accruals and reconciliations.',
          'Monitored cash flow and supported working capital initiatives.',
          'Coordinated with auditors and tax authorities; drove standardization and automation with IT and finance.',
        ],
      },
      {
        title: 'Tax Accounting Supervisor',
        start: 'Jan 2025',
        end: 'Sep 2025',
        points: ['Supervised tax reporting and documentation for timely compliance, and improved audit readiness.'],
      },
      {
        title: 'Finance, Accounting & Tax Staff',
        start: 'Jan 2024',
        end: 'Dec 2024',
        points: ['Handled AR and AP, reconciliations and tax preparation.'],
      },
    ],
  },
  {
    company: 'PT Kuningan Sarana Bersama',
    detail: 'Kuningan',
    start: 'Jul 2020',
    end: 'Dec 2023',
    roles: [
      {
        title: 'Financial Accountant',
        start: 'Jul 2020',
        end: 'Dec 2023',
        points: [
          'Performed monthly bank-to-GL reconciliations and kept GL balances accurate in Zahir.',
          'Delivered timely financial and progress reports.',
          'Supported budgeting and review, contributing to a 7% budget efficiency in 2021.',
        ],
      },
    ],
  },
  {
    company: 'PT Intimulya Multikencana',
    detail: 'Bandung',
    start: 'May 2019',
    end: 'Sep 2019',
    roles: [
      {
        title: 'Accountant (Internship)',
        start: 'May 2019',
        end: 'Sep 2019',
        points: ['Reconciled production operations to the GL and prepared tax data and executive reports.'],
      },
    ],
  },
];

export const earlierRoles = [
  { title: 'Administration', org: 'Sekretariat Daerah Kabupaten Kuningan', years: '2018' },
  { title: 'Assistant Lecturer', org: 'Universitas Widyatama', years: '2016–2017' },
];

export const stats = [
  { label: 'Month-end close, once stock counts are in', value: '1 day' },
  { label: 'Entities consolidated', value: '3' },
  { label: 'Employees on payroll', value: '~100' },
  { label: 'Bank accounts reconciled monthly', value: '10' },
];

export const education = {
  degree: 'Bachelor of Accounting',
  school: 'Universitas Widyatama, Bandung',
  years: '2014 – 2018',
};

export const certifications = ['Xero Certified Associate (Level 1, 2026)', 'Zahir Certified User'];

export const courses = [
  'Power BI Essential Training',
  'Excel Statistics Essential Training 1',
  'Predictive Analytics: Data Mining',
  'Financial Accounting Part 1',
];

export const expertise = [
  'Month-end close',
  'Consolidated reporting',
  'Accounts payable & receivable',
  'Bank reconciliation',
  'Payroll',
  'Budgeting',
  'Tax compliance',
  'Audit coordination',
];

export const languages = ['Indonesian (native)', 'English (professional working)'];
