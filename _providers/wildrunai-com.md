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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://wildrunai.com/security
- group: auth
  href: https://artifacts.apis.io/wildrunai-com/security/wildrunai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wildrunai-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wildrunai-com/llms/wildrunai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wildrunai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wildrunai-com/well-known/wildrunai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wildrunai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wildrunai-com/well-known/wildrunai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wildrunai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wildrunai-com/hosts/wildrunai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wildrunai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wildrunai-com/vendors/wildrunai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wildrunai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wildrunai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wildrunai.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://wildrunai.com/blog
- group: auth
  href: https://artifacts.apis.io/wildrunai-com/security/wildrunai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wildrunai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wildrunai-com/security/wildrunai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wildrunai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wildrunai-com/security/wildrunai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wildrunai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wildrunai.com/
coverage:
  checked: '2026-11-30'
  detail: WildRun AI provides AI-powered SEO services but does not publish any developer API or documentation.
  evidence:
  - status: 200
    url: https://wildrunai.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: WildRun AI provides AI-powered search and local SEO services for businesses in Bend, Oregon. Their platform automates search engine optimization, AI-driven answers, website design, and marketing automation to help local businesses get found in AI answers, maps, and search results. They offer free audits, AI automation for follow‑ups, and tailored website design packages for a range of local service providers.
image: https://wildrunai.com/assets/search-visibility-og.png
layout: provider
modified: '2026-11-28'
name: WildRun AI
nav: Providers
network: true
overview: 'WildRun AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, SEO, Local Business, Marketing Automation, and Oregon.


  WildRun AI''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 14.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WildRun AI Domain Security
  slug: wildrunai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WildRun AI Vulnerability Disclosure
  slug: wildrunai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: WildRun AI Trust Center
  slug: wildrunai-com-trust-center
  summary_line: SOC 2, HIPAA
slug: wildrunai-com
tags:
- Artificial Intelligence
- SEO
- Local Business
- Marketing Automation
- Oregon
website: https://wildrunai.com/
---
