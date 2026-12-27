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
- group: other
  href: https://artifacts.apis.io/eyenuk/hosts/eyenuk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eyenuk-hosts.yml
- group: other
  href: https://artifacts.apis.io/eyenuk/vendors/eyenuk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eyenuk-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.eyenuk.com/resources/news
- group: auth
  href: https://artifacts.apis.io/eyenuk/security/eyenuk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eyenuk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eyenuk.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.eyenuk.com/resources
- group: start
  title: ''
  type: GettingStarted
  url: https://www.eyenuk.com/solutions/screening
- group: operate
  title: ''
  type: Support
  url: https://www.eyenuk.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.eyenuk.com/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eyenuk.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eyenuk.com/terms-and-conditions
coverage:
  checked: '2026-12-01'
  detail: The provider's documentation pages do not expose any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 404
    url: https://www.eyenuk.com/resources/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Eyenuk provides FDA-cleared autonomous AI screening solutions for diabetic retinopathy and other eye conditions. Their EyeArt system enables rapid, accurate detection of vision‑threatening disease, improving access to care for patients in rural, remote and underserved communities. The company emphasizes compliance with HIPAA, GDPR and SOC 2 Type 2, and offers a suite of products for screening, triage and monitoring across diabetic retinopathy, AMD and glaucoma.
image: https://cdn.prod.website-files.com/6a02c716eb50ae20f5747164/6a6936e4c51fefdc9b0f034e_Eyenuk_Webflow_Open%20Graph.png
layout: provider
modified: '2026-12-01'
name: Eyenuk
nav: Providers
network: true
overview: 'Eyenuk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Diabetic Retinopathy, and Medical Imaging.


  Eyenuk''s developer surface includes documentation, getting-started guide, support, engineering blog, and 7 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.4
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eyenuk Domain Security
  slug: eyenuk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eyenuk
tags:
- Company
- Artificial Intelligence
- Healthcare
- Diabetic Retinopathy
- Medical Imaging
website: https://www.eyenuk.com
---
