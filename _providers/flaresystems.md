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
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI design and integration studio offering AI automation for construction and trades.
  name: Flare Systems API
  slug: flare-systems-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/flaresystems/well-known/flaresystems-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flaresystems-security.txt
- group: agent
  href: https://artifacts.apis.io/flaresystems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flare.io/trust
- group: auth
  href: https://artifacts.apis.io/flaresystems/security/flaresystems-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flaresystems-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/flaresystems/llms/flaresystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flaresystems-llms.txt
- group: auth
  href: https://artifacts.apis.io/flaresystems/well-known/flaresystems-flare-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flaresystems-flare-security.txt
- group: agent
  href: https://artifacts.apis.io/flaresystems/well-known/flaresystems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flaresystems-well-known.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flare.io/
- group: start
  title: ''
  type: SignUp
  url: https://signup.flare.io/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flare.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://flare.io/learn/news
- group: company
  title: ''
  type: Blog
  url: https://flare.io/learn/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flare.io/
- group: auth
  href: https://artifacts.apis.io/flaresystems/security/flaresystems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flaresystems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flaresystems/security/flaresystems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flaresystems-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/flaresystems/hosts/flaresystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flaresystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/flaresystems/vendors/flaresystems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flaresystems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/flaresystems/security/flaresystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flaresystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flare.io
coverage:
  checked: '2026-12-02'
  detail: Main website renders content via JavaScript, preventing machine-readable extraction of API specifications.
  evidence:
  - status: 200
    url: https://flaresystems.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Flare offers identity exposure management and cyber threat intelligence services that help enterprises detect compromised identities across employees, customers, API keys and service accounts. The platform matches leaked credentials and stealer logs to internal identities and can automatically revoke access or reset sessions to prevent account takeover. It also provides dark‑web and forum monitoring, delivering indicators of compromise and attacker techniques to security teams.
image: https://flare.io/wp-content/uploads/flare-cybersecurity.jpg
layout: provider
modified: '2026-12-02'
name: Flaresystems
nav: Providers
network: true
overview: 'Flaresystems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Exposure Management, Threat Intelligence, Dark Web Monitoring, API Security, and Enterprise Security.


  Flaresystems'' developer surface includes signup flow, engineering blog, documentation, and 16 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 20.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 76.8
    operational_transparency: 23.8
  previous_composite: 22.5
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flaresystems Domain Security
  slug: flaresystems-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Flaresystems Vulnerability Disclosure
  slug: flaresystems-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Flaresystems Trust Center
  slug: flaresystems-trust-center
  summary_line: SOC 2
slug: flaresystems
tags:
- Identity Exposure Management
- Threat Intelligence
- Dark Web Monitoring
- API Security
- Enterprise Security
website: https://flare.io
---
