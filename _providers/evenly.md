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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/evenly/llms/evenly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evenly-llms.txt
- group: agent
  href: https://artifacts.apis.io/evenly/well-known/evenly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evenly-well-known.yml
- group: other
  href: https://artifacts.apis.io/evenly/hosts/evenly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evenly-hosts.yml
- group: auth
  href: https://artifacts.apis.io/evenly/security/evenly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evenly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evenly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.evenly.com/dentists/why-evenly/
- group: operate
  title: ''
  type: Support
  url: https://www.evenly.com/dentists/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evenly.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evenly.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/evenly/terms/evenly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evenly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evenly/privacy/evenly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evenly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evenly/eligibility/evenly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evenly-eligibility.yml
created: '2026-10-22'
description: Evenly provides a cloud‑based platform for dental practices to manage Invisalign and other clear‑aligner treatments. By combining tele‑orthodontic expertise with a SaaS workflow, Evenly helps dentists increase revenue, streamline case management, and deliver remote patient monitoring. The service includes treatment planning, specialist consultations, and a patient portal, enabling practices to keep cases in‑house while offering high‑tech, high‑touch care.
image: https://www.evenly.com/wp-content/uploads/Evenly_Logo_Blue-1024x343.png
layout: provider
modified: '2026-10-22'
name: Evenly
nav: Providers
network: true
overview: 'Evenly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Orthodontics, Software-as-a-Service, and Healthcare.


  Evenly''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 12.1
      score: 11.3
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evenly/evenly-2026-11-03T131656.png
security:
- kind: domain-security
  name: Evenly Domain Security
  slug: evenly-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evenly
tags:
- Company
- Dental
- Orthodontics
- Software-as-a-Service
- Healthcare
website: https://www.evenly.com/
---
