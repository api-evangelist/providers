---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.segmed.ai/
- group: auth
  href: https://artifacts.apis.io/segmed/security/segmed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/segmed-trust-center.yml
- group: design
  href: https://artifacts.apis.io/segmed/lifecycle/segmed-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/segmed-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/segmed/llms/segmed-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/segmed-llms.txt
- group: other
  href: https://artifacts.apis.io/segmed/hosts/segmed-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/segmed-hosts.yml
- group: other
  href: https://artifacts.apis.io/segmed/vendors/segmed-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/segmed-vendors.yml
- group: build
  href: https://artifacts.apis.io/segmed/packages/segmed-packages.yml
  title: ''
  type: SDKs
  url: packages/segmed-packages.yml
- group: build
  href: https://artifacts.apis.io/segmed/packages/segmed-packages.yml
  title: ''
  type: Packages
  url: packages/segmed-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://segmedopenda.statuspage.io
- group: company
  title: ''
  type: Newsroom
  url: https://segmed.ai/news
- group: auth
  href: https://artifacts.apis.io/segmed/security/segmed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segmed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://segmed.ai
- group: company
  title: ''
  type: Blog
  url: https://segmed.ai/resources/blog
- group: start
  title: ''
  type: Login
  url: https://openda.segmed.ai/login
- group: operate
  title: ''
  type: Support
  url: https://segmed.ai/resources/help
- group: start
  title: ''
  type: GettingStarted
  url: https://segmed.ai/resources/help/getting-started-openda
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://segmed.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://segmed.ai/legal/terms-of-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/segmed
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://segmed.ai/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://segmed.ai/legal/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.segmed.ai/subprocessors
coverage:
  checked: '2026-12-23'
  detail: Segmed sells de-identified imaging data through Openda, a login-gated web app whose help center documents only UI search, ordering and Backblaze B2 download credentials; no API, SDK or developer docs are published, and api.segmed.ai does not resolve.
  evidence:
  - status: 200
    url: https://segmed.ai/resources/help
  - status: 200
    url: https://segmed.ai/resources/help/exporting-data
  - status: 200
    url: https://openda.segmed.ai/
  - status: 200
    url: https://segmed.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Segmed provides de‑identified, high‑quality real‑world medical imaging data linked to radiology reports and longitudinal clinical records. It supplies millions of regulatory‑grade images—including CT, MRI, X‑ray, ultrasound, PET/CT, PET/MR, DEXA, mammography, echocardiography, and fluoroscopy—to AI developers, life‑sciences teams, and medical‑device companies for research, model training, and regulatory evidence. The data is delivered through its Openda platform in compliance with HIPAA requirements.
image: https://cdn.prod.website-files.com/6669e17ae41ad54eb66df946/682b8f8bd0d9024b4274dad2_opengraph.avif
layout: provider
modified: '2026-12-23'
name: Segmed
nav: Providers
network: true
overview: 'Segmed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Imaging Data, AI Development, Life Sciences, Medical Devices, and Regulatory Evidence.


  Segmed''s developer surface includes engineering blog, support, getting-started guide, and 19 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 21.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Segmed Domain Security
  slug: segmed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Segmed Trust Center
  slug: segmed-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, HIPAA
slug: segmed
tags:
- Medical Imaging Data
- AI Development
- Life Sciences
- Medical Devices
- Regulatory Evidence
- Data Platform
website: https://segmed.ai
---
