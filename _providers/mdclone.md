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
  href: https://artifacts.apis.io/mdclone/security/mdclone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdclone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mdclone.com
- group: company
  title: ''
  type: About
  url: https://mdclone.com/about-mdclone/
- group: company
  title: ''
  type: Blog
  url: https://mdclone.com/product-resources/blog/
- group: operate
  title: ''
  type: Support
  url: https://mdclone.atlassian.net/servicedesk/customer/portal/7
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mdclone.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mdclone
- group: other
  href: https://artifacts.apis.io/mdclone/privacy/mdclone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mdclone-privacy-policy.yml
created: '2026-07-17'
description: 'MDClone is a healthcare data company whose ADAMS platform gives health systems, life-sciences organizations, and researchers self-service access to explore, analyze, and share clinical data. Its signature capability is a synthetic-data engine that generates non-reversible, artificially created datasets which preserve the statistical characteristics and correlations of real patient data without carrying any protected health information (PHI), removing re-identification risk. The platform lets users organize source data, generate synthetic versions on demand, run analytics, and apply generative AI to accelerate research and improve patient outcomes. MDClone is enterprise/customer-gated: access, support, and any programmatic data-export API are provisioned to licensed customers rather than published as a public developer program.'
image: https://mdclone.com/wp-content/uploads/2023/11/MDClone_Logo_Color.svg
layout: provider
modified: '2026-07-20'
name: MDClone
nav: Providers
network: true
overview: 'MDClone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Synthetic Data, Data Analytics, and Clinical Data.


  MDClone''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.26
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mdclone/mdclone-2026-08-07T172251.png
security:
- kind: domain-security
  name: MDClone Domain Security
  slug: mdclone-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mdclone
tags:
- Company
- Healthcare
- Synthetic Data
- Data Analytics
- Clinical Data
- Health Data
- Privacy
- Life Sciences
- Artificial Intelligence
website: https://www.mdclone.com
---
