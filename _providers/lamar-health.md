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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://lamarhealth.com/trust
- group: agent
  href: https://artifacts.apis.io/lamar-health/llms/lamar-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lamar-health-llms.txt
- group: other
  href: https://artifacts.apis.io/lamar-health/hosts/lamar-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lamar-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/lamar-health/vendors/lamar-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lamar-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lamarhealth.com/company/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lamarhealth.com/company/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lamarhealth.com/product-features/pricing
- group: other
  title: ''
  type: Leadership
  url: https://lamarhealth.com/company/team
- group: company
  title: ''
  type: Blog
  url: https://lamarhealth.com/blog
- group: auth
  href: https://artifacts.apis.io/lamar-health/security/lamar-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lamar-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lamar-health/security/lamar-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lamar-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lamarhealth.com
coverage:
  checked: '2026-12-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable API contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.lamarhealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Lamar Health provides a cloud‑based platform that automates prior authorizations for healthcare providers, reducing staff time by up to 97%. The service streamlines the complex medication access workflow, enabling faster patient therapy initiation and eliminating back‑and‑forth communication with payers. Users can get set up in under an hour, and the platform integrates with existing EHRs and pharmacy systems to improve efficiency and compliance.
image: https://lamarhealth.com/og.png
layout: provider
modified: '2026-12-20'
name: Lamar Health
nav: Providers
network: true
overview: 'Lamar Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Automation, Prior Authorization, Cloud Platform, and Y Combinator.


  Lamar Health''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Lamar Health Plans Pricing
  plan_count: 0
  slug: lamar-health-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lamar Health Domain Security
  slug: lamar-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lamar Health Trust Center
  slug: lamar-health-trust-center
  summary_line: SOC 2, HIPAA
slug: lamar-health
tags:
- Healthcare
- Automation
- Prior Authorization
- Cloud Platform
- Y Combinator
website: https://lamarhealth.com
---
