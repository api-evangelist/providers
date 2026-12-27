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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/ai-hospitality-group/security/ai-hospitality-group-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ai-hospitality-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ai-hospitality-group/well-known/ai-hospitality-group-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ai-hospitality-group-security.txt
- group: agent
  href: https://artifacts.apis.io/ai-hospitality-group/well-known/ai-hospitality-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai-hospitality-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/ai-hospitality-group/hosts/ai-hospitality-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-hospitality-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-hospitality-group/vendors/ai-hospitality-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-hospitality-group-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aihg.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aihg.com/privacy
- group: auth
  href: https://artifacts.apis.io/ai-hospitality-group/security/ai-hospitality-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-hospitality-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ai-hospitality-group/security/ai-hospitality-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-hospitality-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aihg.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://aihg.com/
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: AI Hospitality Group is an AI-native hotel management company that provides an operating system to coordinate back‑office operations, enabling hotel staff to focus on guest experience and team efficiency. The platform leverages artificial intelligence to automate routine tasks, optimize resource allocation, and deliver data‑driven insights across property management, revenue management, and guest services. Founded with backing from Sierra Ventures, AIHG aims to transform hospitality through scalable, cloud‑based solutions that integrate seamlessly with existing hotel technology stacks.
image: https://aihg.com/img/mark/aihg-social.png
layout: provider
modified: '2026-12-06'
name: AI Hospitality Group
nav: Providers
network: true
overview: AI Hospitality Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hotel Management, AI Services, Hospitality Operations, Third‑Party Operator, and Revenue Management.
random_paper: 19
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.37
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-hospitality-group/ai-hospitality-group-2026-12-08T092007.png
security:
- kind: domain-security
  name: AI Hospitality Group Domain Security
  slug: ai-hospitality-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Hospitality Group Vulnerability Disclosure
  slug: ai-hospitality-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ai-hospitality-group
tags:
- Hotel Management
- AI Services
- Hospitality Operations
- Third‑Party Operator
- Revenue Management
website: https://aihg.com/
---
