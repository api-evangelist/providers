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
  url: https://trust.ridgeline.ai/
- group: auth
  href: https://artifacts.apis.io/ridgeline-ai/security/ridgeline-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ridgeline-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ridgeline-ai/llms/ridgeline-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ridgeline-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/ridgeline-ai/well-known/ridgeline-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ridgeline-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/ridgeline-ai/well-known/ridgeline-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ridgeline-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/ridgeline-ai/well-known/ridgeline-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ridgeline-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ridgeline-ai/hosts/ridgeline-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ridgeline-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ridgeline-ai/vendors/ridgeline-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ridgeline-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ridgeline.ai/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://ridgeline.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridgeline.ai/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://ridgeline.ai/company/news
- group: other
  title: ''
  type: Leadership
  url: https://ridgeline.ai/company/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://ridgeline.ai/customer-experience/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ridgeline.ai/
- group: auth
  href: https://artifacts.apis.io/ridgeline-ai/security/ridgeline-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ridgeline-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ridgeline-ai/security/ridgeline-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ridgeline-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ridgeline-ai/security/ridgeline-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ridgeline-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ridgeline.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.ridgeline.ai/mcp/v1
  - status: 200
    url: https://ridgeline.ai
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Ridgeline AI is a front‑to‑back system of record for investment managers, offering a real‑time data set and embedded AI to automate complexity, accelerate collaboration, and deliver tailored client experiences at scale without added headcount or risk. The platform enables sophisticated portfolio strategies, risk management, and client reporting, positioning firms to lead confidently and disrupt the status quo.
image: https://cdn.prod.website-files.com/6126ab68c73f925bdc355c97/66deff63850defab27724302_Ridgeline%20x1.jpg
layout: provider
modified: '2026-12-14'
name: Ridgeline Ai
nav: Providers
network: true
overview: 'Ridgeline Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment, Artificial Intelligence, Portfolio, and Fintech.


  Ridgeline Ai''s developer surface includes support, getting-started guide, and 17 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 19.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: derived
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
  name: Ridgeline Ai Domain Security
  slug: ridgeline-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ridgeline Ai Vulnerability Disclosure
  slug: ridgeline-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ridgeline Ai Trust Center
  slug: ridgeline-ai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR
slug: ridgeline-ai
tags:
- Company
- Investment
- Artificial Intelligence
- Portfolio
- Fintech
website: https://ridgeline.ai
---
