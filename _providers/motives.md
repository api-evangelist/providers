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
- description: Motives provides an AI‑powered qualitative research platform with interview recording, transcription, and analysis.
  name: Motives API
  slug: motives-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/motives/security/motives-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/motives-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/motives/llms/motives-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motives-llms.txt
- group: auth
  href: https://artifacts.apis.io/motives/well-known/motives-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/motives-www-security.txt
- group: auth
  href: https://artifacts.apis.io/motives/well-known/motives-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/motives-security.txt
- group: agent
  href: https://artifacts.apis.io/motives/well-known/motives-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motives-well-known.yml
- group: other
  href: https://artifacts.apis.io/motives/hosts/motives-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/motives-hosts.yml
- group: other
  href: https://artifacts.apis.io/motives/vendors/motives-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/motives-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motives.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motives.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://motives.ai/use-cases/pricing-value-testing
- group: operate
  title: ''
  type: ChangeLog
  url: https://motives.ai/category/whats-new
- group: company
  title: ''
  type: Blog
  url: https://motives.ai/blog
- group: company
  title: ''
  type: Website
  url: https://motives.ai/
- group: auth
  href: https://artifacts.apis.io/motives/security/motives-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/motives-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/motives/security/motives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motives-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motives.ai/
created: '2026-12-22'
description: Motives is an AI‑powered qualitative research platform that transforms video interviews into actionable insights. It offers AI‑moderated interview recording, multilingual transcription, cross‑analysis, and expert‑backed findings delivered in under a week, enabling brands to make faster, data‑driven decisions.
image: https://cdn.prod.website-files.com/66fd4a5bd0548267d78667e9/69772ec400aa087321524776_Meta.png
layout: provider
modified: '2026-12-22'
name: Motives
nav: Providers
network: true
overview: 'Motives is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Qualitative Research, Video Interviews, Market Research, and Automation.


  Motives'' developer surface includes pricing, changelog, engineering blog, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 16.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Motives Domain Security
  slug: motives-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Motives Vulnerability Disclosure
  slug: motives-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: motives
tags:
- Artificial Intelligence
- Qualitative Research
- Video Interviews
- Market Research
- Automation
website: https://motives.ai/
---
