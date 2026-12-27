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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
  score: 5.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Social Cooks, as documented on the developer resources page.
  name: Social Cooks API
  slug: social-cooks-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/socialcooks-com/security/socialcooks-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/socialcooks-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/socialcooks-com/llms/socialcooks-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialcooks-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/socialcooks-com/well-known/socialcooks-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/socialcooks-com-security.txt
- group: agent
  href: https://artifacts.apis.io/socialcooks-com/well-known/socialcooks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialcooks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialcooks-com/hosts/socialcooks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialcooks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialcooks-com/vendors/socialcooks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialcooks-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialcooks.com/en/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialcooks.com/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://socialcooks.com/blog/was-ist-cac
- group: auth
  href: https://artifacts.apis.io/socialcooks-com/security/socialcooks-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/socialcooks-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/socialcooks-com/security/socialcooks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialcooks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialcooks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://socialcooks.com/ressourcen
- group: start
  title: ''
  type: GettingStarted
  url: https://socialcooks.com/en
coverage:
  checked: '2026-11-25'
  detail: Developer resources page loads content via JavaScript, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://socialcooks.com/ressourcen
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: 'socialcooks-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://socialcooks.com/og-default.jpg
layout: provider
modified: '2026-11-24'
name: Social Cooks
nav: Providers
network: true
overview: 'Social Cooks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Paid Social, Ecommerce Marketing, Creative Engineering, and Feed Hacking.


  Social Cooks'' developer surface includes engineering blog, documentation, getting-started guide, and 11 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Social Cooks Domain Security
  slug: socialcooks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Social Cooks Vulnerability Disclosure
  slug: socialcooks-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: socialcooks-com
tags:
- Social Media
- Paid Social
- Ecommerce Marketing
- Creative Engineering
- Feed Hacking
- TikTok Ads
- Snapchat Ads
- Meta Ads
website: https://socialcooks.com/
---
