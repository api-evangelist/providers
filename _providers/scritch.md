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
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/scritch/llms/scritch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scritch-llms.txt
- group: other
  href: https://artifacts.apis.io/scritch/hosts/scritch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scritch-hosts.yml
- group: other
  href: https://artifacts.apis.io/scritch/vendors/scritch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scritch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scritch/security/scritch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scritch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scritchai.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.scritchai.com/
- group: operate
  title: ''
  type: Support
  url: https://support.scritchai.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scritchai.com/privacy
- group: commercial
  title: SMS Terms and Conditions
  type: TermsOfService
  url: https://www.scritchai.com/sms-terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scritch
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ScritchVet
coverage:
  checked: '2026-12-23'
  detail: scritchai.com markets the Emily AI veterinary receptionist and links only a customer login dashboard and an empty Pylon support knowledge base; no developer docs, API reference, OpenAPI, SDK or llms.txt is published on any Scritch host.
  evidence:
  - status: 200
    url: https://www.scritchai.com/
  - status: 404
    url: https://www.scritchai.com/llms.txt
  - status: 200
    url: https://support.scritchai.com/
  - status: 200
    url: https://portal.scritchai.com/
  - status: 403
    url: https://portal.scritchai.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Scritch, Inc. is a Y Combinator-backed San Francisco startup building AI agents for veterinary medicine. Its AI receptionist, Emily, answers veterinary practice phone calls 24/7, schedules, reschedules, cancels and confirms appointments, creates new client and patient records, triages sick patients, sends signed-off medical records, handles prescription requests and transfers callers to staff, integrating with the practice management system and phone system. Scritch publishes no public developer API; customers use a web dashboard and a Pylon-hosted support knowledge base.
image: https://www.scritchai.com/images/logo.png
layout: provider
modified: '2026-12-23'
name: Scritch
nav: Providers
network: true
overview: 'Scritch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Artificial Intelligence, AI Agents, and Voice AI.


  Scritch''s developer surface includes support and 10 more developer resources.'
plans:
- name: Scritch Plans Pricing
  plan_count: 0
  slug: scritch-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Scritch Rate Limits
  slug: scritch-rate-limits
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scritch Domain Security
  slug: scritch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scritch
tags:
- Company
- Veterinary
- Artificial Intelligence
- AI Agents
- Voice AI
- Receptionist
- Healthcare
website: https://www.scritchai.com/
---
