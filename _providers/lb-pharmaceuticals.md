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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://ir.lbpharma.us/investors/news/
- group: auth
  href: https://artifacts.apis.io/lb-pharmaceuticals/security/lb-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lb-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lbpharma.us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lbpharma.us/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://lbpharma.us/contact/
- group: other
  href: https://artifacts.apis.io/lb-pharmaceuticals/privacy/lb-pharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lb-pharmaceuticals-privacy-policy.yml
coverage:
  checked: '2026-08-23'
  detail: LB Pharmaceuticals is a clinical-stage drug developer whose entire web presence is a WordPress marketing and investor-relations site; the only machine-readable surface is the stock WordPress core REST API at lbpharma.us/wp-json/ (222 routes, every namespace a CMS plugin such as contact-form-7, redirection and wp-smush), with no product API, no developer or docs subdomain (api./docs./developer.lbpharma.us all NXDOMAIN), no GitHub organization and no published client library.
  evidence:
  - status: 200
    url: https://lbpharma.us/wp-json/
  - status: 404
    url: https://lbpharma.us/openapi.json
  - status: 404
    url: https://lbpharma.us/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/lbpharma
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'LB Pharmaceuticals Inc (Nasdaq: LBRX) is a clinical-stage biopharmaceutical company headquartered at One Pennsylvania Plaza, New York, developing novel therapies for neuropsychiatric diseases including schizophrenia and bipolar depression. Its lead asset, LB-102, is an oral small-molecule benzamide antipsychotic with potent D2, D3 and 5HT7 antagonism, positioned to become the first benzamide antipsychotic approved for neuropsychiatric disorders in the United States. The company reported positive Phase 2 schizophrenia results from its NOVA1 trial in January 2025 and initiated the ILLUMINATE-1 Phase 2 bipolar depression trial in January 2026. LB Pharmaceuticals is a drug developer, not a software vendor: it publishes no public API, developer portal, SDK or machine-readable contract, and its web presence is a WordPress corporate and investor-relations site.'
image: https://lbpharma.us/wp-content/uploads/2026/03/LBlogo-color_final-opt.png
layout: provider
modified: '2026-10-06'
name: LB Pharmaceuticals
nav: Providers
network: true
overview: 'LB Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Health.


  LB Pharmaceuticals'' developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lb-pharmaceuticals/lb-pharmaceuticals-2026-09-02T150223.png
security:
- kind: domain-security
  name: LB Pharmaceuticals Domain Security
  slug: lb-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lb-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Health
- Clinical Trials
- Neuroscience
- Drug Development
website: https://lbpharma.us/
---
