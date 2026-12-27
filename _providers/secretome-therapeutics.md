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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/secretome-therapeutics/security/secretome-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secretome-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secretometherapeutics.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secretometherapeutics.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secretometherapeutics.com/privacy-policy
- group: company
  title: ''
  type: News
  url: https://secretometherapeutics.com/news-publications
- group: operate
  title: ''
  type: PressReleases
  url: https://secretometherapeutics.com/press-releases
- group: other
  title: ''
  type: Team
  url: https://secretometherapeutics.com/team
- group: operate
  title: ''
  type: Contact
  url: https://secretometherapeutics.com/contact
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/secretome-therapeutics_stock/
- group: agent
  href: https://artifacts.apis.io/secretome-therapeutics/llms/secretome-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secretome-therapeutics-llms.txt
coverage:
  checked: '2026-08-26'
  detail: Secretome Therapeutics is a clinical-stage cell-therapy developer whose only web property is a VendorGroup/Kscope investor-relations site with seven marketing pages and no developer section; that platform answers HTTP 200 with the homepage HTML for every unknown path, so /openapi.json, /graphql, /llms.txt and all seven /.well-known/ probes returned soft-404 HTML shells rather than documents, and no GitHub organisation, npm or PyPI package exists under the company name.
  evidence:
  - status: 200
    url: https://secretometherapeutics.com/openapi.json
  - status: 200
    url: https://secretometherapeutics.com/.well-known/agent-card.json
  - status: 200
    url: https://secretometherapeutics.com/.well-known/security.txt
  - status: 404
    url: https://api.github.com/orgs/secretome-therapeutics
  - status: 200
    url: https://secretometherapeutics.com/our-science
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Secretome Therapeutics is a clinical-stage biotechnology company (formerly NeoProgen, founded 2018) developing allogeneic, off-the-shelf regenerative therapies derived from neonatal cardiac progenitor cells (nCPCs). Its lead candidate STM-01, and the cell-free secretome STM-2, target heart failure with preserved ejection fraction (HFpEF), dilated cardiomyopathy (DCM) and Duchenne muscular dystrophy associated cardiomyopathy, and are in Phase 1 clinical study. The company publishes a corporate and investor-relations website covering its science, pipeline, team, patient/expanded-access policy and press releases; it publishes no developer program, API, SDK or machine-readable contract of any kind.
image: https://storage.googleapis.com/vendorgroup-assets/site/c26b1537-b667-48ad-bd88-c03a4a03b51d/2026/03/20/69bc8e242fbd420ce21e43d1/secretome-social.jpg
layout: provider
modified: '2026-08-26'
name: Secretome Therapeutics
nav: Providers
network: true
overview: 'Secretome Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Regenerative Medicine, and Cell Therapy.


  Secretome Therapeutics'' developer surface includes product news and 9 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.62
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secretome-therapeutics/secretome-therapeutics-2026-09-02T154723.png
security:
- kind: domain-security
  name: Secretome Therapeutics Domain Security
  slug: secretome-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS
slug: secretome-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Regenerative Medicine
- Cell Therapy
- Cardiology
- Clinical Stage
- Life Sciences
- Healthcare
website: https://secretometherapeutics.com/
---
