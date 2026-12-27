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
api_count: 1
apis:
- description: Arrikto provides MLOps platform APIs documented at the Arrikto Academy.
  name: Arrikto API
  slug: arrikto-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/arrikto/hosts/arrikto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arrikto-hosts.yml
- group: other
  href: https://artifacts.apis.io/arrikto/vendors/arrikto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arrikto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/arrikto/security/arrikto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrikto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arrikto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://academy.arrikto.com/
- group: company
  title: ''
  type: Blog
  url: https://www.arrikto.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.arrikto.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arrikto.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arrikto.com/legal/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/arrikto/terms/arrikto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arrikto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arrikto/privacy/arrikto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arrikto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arrikto/eligibility/arrikto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arrikto-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/arrikto/data-license/arrikto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arrikto-data-license.yml
coverage:
  checked: 2026-09-26
  detail: Academy documentation is a JavaScript‑rendered site with no discoverable OpenAPI spec.
  evidence:
  - status: 404
    url: https://academy.arrikto.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Arrikto provides MLOps solutions that enable scalable machine learning model deployment on Kubernetes. Their platform offers storage, data management, and AI workload orchestration for industries such as retail, finance, oil & gas, healthcare, and telecommunications. Arrikto also offers on‑demand courses and an academy for Kubeflow and MLOps training, helping organizations accelerate AI initiatives.
image: https://www.arrikto.com/wp-content/uploads/2022/04/arrikto-black-bgnd-fb.png
layout: provider
modified: '2026-09-26'
name: Arrikto
nav: Providers
network: true
overview: 'Arrikto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MLOps, Kubernetes, Artificial Intelligence, and Data Management.


  Arrikto''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arrikto/arrikto-2026-10-11T100343.png
security:
- kind: domain-security
  name: Arrikto Domain Security
  slug: arrikto-domain-security
  summary_line: TLSv1.3 · HSTS
slug: arrikto
tags:
- Company
- MLOps
- Kubernetes
- Artificial Intelligence
- Data Management
website: https://www.arrikto.com/
---
