---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sameday/plans/sameday-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sameday-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sameday/llms/sameday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sameday-llms.txt
- group: other
  href: https://artifacts.apis.io/sameday/hosts/sameday-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sameday-hosts.yml
- group: build
  href: https://artifacts.apis.io/sameday/integrations/sameday-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sameday-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sameday/vendors/sameday-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sameday-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sameday/security/sameday-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sameday-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sameday/security/sameday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sameday-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sameday.ai/
- group: company
  title: ''
  type: About
  url: https://sameday.ai/about
- group: commercial
  title: ''
  type: Pricing
  url: https://sameday.ai/pricing
- group: build
  title: ''
  type: Integrations
  url: https://sameday.ai/integrations
- group: auth
  title: ''
  type: Security
  url: https://sameday.ai/security
- group: operate
  title: ''
  type: Contact
  url: https://sameday.ai/contact
- group: start
  title: ''
  type: Login
  url: https://app.sameday.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sameday.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sameday.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/samedayai
created: '2026-12-23'
description: Sameday (Sameday AI Inc., sameday.ai, formerly gosameday.com) builds an AI front office for home service businesses such as HVAC, plumbing, pest control, roofing, electrical and cleaning companies. Its conversational AI agents answer inbound calls, book jobs into the schedule, run follow-up campaigns and coach staff, alongside a phone system, softphone and integrations with field service software. Founded in 2022 by home service operators Aaron Cooper and Max Forsey and backed by Y Combinator. No public developer API, documentation or reference was found on its site.
image: https://sameday.ai/media/cms/67a655fdcf08a754e6b31936.jpg
layout: provider
modified: '2026-12-23'
name: Sameday
nav: Providers
network: true
overview: 'Sameday is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice AI, AI Receptionist, and Home Services.


  Sameday''s developer surface includes pricing and 16 more developer resources.'
plans:
- name: Sameday Plans Pricing
  plan_count: 3
  slug: sameday-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Sameday Rate Limits
  slug: sameday-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 17.9
      score: 19.3
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.33
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sameday Domain Security
  slug: sameday-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Sameday Vulnerability Disclosure
  slug: sameday-vulnerability-disclosure
  summary_line: no policy recorded
slug: sameday
tags:
- Company
- Artificial Intelligence
- Voice AI
- AI Receptionist
- Home Services
- Call Answering
- Scheduling
- Y Combinator
website: https://sameday.ai/
---
