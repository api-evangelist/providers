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
- description: Surest provides an employer‑sponsored health plan platform. The members page describes the plan, resources, and login options.
  name: Surest API
  slug: surest-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/surest/conformance/surest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surest-conformance.yml
- group: agent
  href: https://artifacts.apis.io/surest/llms/surest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surest-llms.txt
- group: other
  href: https://artifacts.apis.io/surest/hosts/surest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/surest-hosts.yml
- group: other
  href: https://artifacts.apis.io/surest/vendors/surest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/surest-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.surest.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.surest.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.surest.com/blog/
- group: auth
  href: https://artifacts.apis.io/surest/security/surest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surest.com
coverage:
  checked: '2026-12-18'
  detail: The provider’s documentation is available as markdown pages but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.surest.com/members.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Surest provides an employer‑sponsored health plan that is ACA‑compliant and available to employers with two or more employees. The plan can be offered on a self‑funded, fully insured, or level‑funded basis, giving flexibility to meet diverse workforce needs. Surest’s platform includes tools for enrollment, benefits management, and compliance, and it integrates with UnitedHealthcare as its parent organization. The service emphasizes preventive care, chronic condition support, and transparent pricing, aiming to improve employee health outcomes while controlling costs for employers.
image: https://www.surest.com/media_15e2b1bfb44f5ffc3415795a53471bc8b360b1e20.jpg?width=1200&format=pjpg&optimize=medium
layout: provider
modified: '2026-12-17'
name: Surest
nav: Providers
network: true
overview: 'Surest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Benefits, Employer Sponsored, ACA, and UnitedHealthcare.


  Surest''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 12.1
      score: 13.9
      weight: 0.15
    base: 12.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Surest Domain Security
  slug: surest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: surest
tags:
- Health
- Benefits
- Employer Sponsored
- ACA
- UnitedHealthcare
website: https://surest.com
---
