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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mindset-health/llms/mindset-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mindset-health-llms.txt
- group: agent
  href: https://artifacts.apis.io/mindset-health/well-known/mindset-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mindset-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/mindset-health/hosts/mindset-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mindset-health-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mindsethealth.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mindsethealth.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/mindset-health/security/mindset-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mindset-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mindset-health/security/mindset-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindset-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mindsethealth.com
coverage:
  checked: '2026-12-22'
  detail: No public API documentation or machine-readable contract was found; attempts to fetch OpenAPI files from the API host returned 404.
  evidence:
  - status: 404
    url: https://api.mindsethealth.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Mindset Health provides AI‑driven therapeutic programs that target chronic conditions such as pain, IBS, menopause, and anxiety. By combining clinically validated behavioral techniques with software delivered on mobile devices, they aim to rewire brain‑body pathways and improve outcomes where traditional drugs fall short. The company works with academic researchers and health providers, serving hundreds of thousands of patients and millions of covered lives across the United States.
image: https://www.mindsethealth.com/opengraph-image?3483c21f197eba04
layout: provider
modified: '2026-12-21'
name: Mindset Health
nav: Providers
network: true
overview: Mindset Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Artificial Intelligence, Therapeutics, and Chronic Conditions.
random_paper: 31
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mindset Health Domain Security
  slug: mindset-health-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Mindset Health Trust Center
  slug: mindset-health-trust-center
  summary_line: trust center published
slug: mindset-health
tags:
- Company
- Health
- Artificial Intelligence
- Therapeutics
- Chronic Conditions
website: https://www.mindsethealth.com
---
