---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://www.ansys.com'', ''status'': 301, ''note'': ''declared website redirects to https://ansys.synopsys.com/ — a different registrable domain (ansys.com -> synopsys.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Open-source Python ecosystem for Ansys products. The pyansys metapackage bundles 45+ libraries including PyMAPDL (Mechanical APDL), PyFluent (Fluent CFD), PyAEDT (Electronics Desktop / HFSS / Maxwell '
  name: PyAnsys
  slug: pyansys
- description: Ansys Cloud delivers on-demand HPC and Ansys product instances on Microsoft Azure for burst simulation workloads. Cloud access is gated through commercial entitlement and the Ansys Cloud portal; no pu
  name: Ansys Cloud
  slug: cloud
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/ansys/plans/ansys-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ansys-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ansys/rate-limits/ansys-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ansys-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ansys/finops/ansys-finops.yml
  title: ''
  type: FinOps
  url: finops/ansys-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ansys/pyansys/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/ansys/pyansys/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ansys/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ansys/.github/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ansys/pyansys/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/ansys/security/ansys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ansys.com
- group: other
  title: ''
  type: Products
  url: https://www.ansys.com/products
- group: other
  title: ''
  type: AllProducts
  url: https://www.ansys.com/products/all-products
- group: operate
  title: ''
  type: ReleaseHighlights
  url: https://www.ansys.com/products/release-highlights
- group: docs
  title: ''
  type: Documentation
  url: https://ansyshelp.ansys.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ansys.com
- group: other
  title: ''
  type: PyAnsys
  url: https://docs.pyansys.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ansys
- group: other
  title: ''
  type: AnsysCloud
  url: https://www.ansys.com/it-solutions/ansys-cloud
- group: learn
  title: ''
  type: AnsysLearningHub
  url: https://www.ansys.com/training-center/ansys-learning-hub
- group: other
  title: ''
  type: AnsysInnovationSpace
  url: https://innovationspace.ansys.com
- group: other
  title: ''
  type: Academic
  url: https://www.ansys.com/academic
- group: other
  title: ''
  type: AppStore
  url: https://catalog.ansys.com
- group: company
  title: ''
  type: Blog
  url: https://www.ansys.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ansys-inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/ansysinc
- group: operate
  title: ''
  type: Support
  url: https://www.ansys.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ansys.com/contact-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ansys.com/legal/trust-center
- group: commercial
  href: https://artifacts.apis.io/ansys/terms/ansys-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ansys-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/ansys/data-license/ansys-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ansys-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ansys/pyfluent-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ansys/pycfx-mcp
created: '2026-05-23'
description: Ansys is a global engineering simulation company (now part of Synopsys) with a deep portfolio spanning structures (Mechanical, LS-DYNA, Motion), fluids (Fluent, CFX, Rocky), electronics (HFSS, Maxwell, SIwave, Icepak), semiconductors (RedHawk, Totem), optics, photonics, materials (Granta), 3D design (Discovery, SpaceClaim), embedded software (SCADE), and systems (optiSLang, Twin Builder). Ansys also runs Ansys Cloud for burst HPC and offers Ansys Apps in the Cloud. The primary public developer surface is PyAnsys — an open-source family of 45+ Python packages on GitHub (ansys/pyansys metapackage) that wrap individual Ansys products as Pythonic interfaces. There is no public web REST API portal; programmatic access is licensed per product and driven through PyAnsys, ACT (Ansys Customization Toolkit), product scripting (MAPDL, Fluent TUI/Scheme), and Ansys Cloud.
finops:
- has_sources: false
  method: generated
  name: Ansys Finops
  primary_unit: ''
  service_category: API
  slug: ansys-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ansys.png
layout: provider
modified: '2026-05-23'
name: Ansys
nav: Providers
network: true
overview: 'Ansys is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Simulation, Engineering, CAE, CFD, and FEA.


  Ansys'' developer surface includes documentation, GitHub presence, engineering blog, YouTube channel, support, pricing, and 26 more developer resources.'
plans:
- name: Ansys Plans Pricing
  plan_count: 1
  slug: ansys-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Ansys Rate Limits
  slug: ansys-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 4.61
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 65.0
  previous_composite: 21.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ansys/ansys-2026-06-20T172024.png
security:
- kind: domain-security
  name: Ansys Domain Security
  slug: ansys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ansys
tags:
- Simulation
- Engineering
- CAE
- CFD
- FEA
- Electromagnetics
- Multiphysics
- Cloud
- Python
- SDK
website: https://www.ansys.com
---
