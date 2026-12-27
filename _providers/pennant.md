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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getpennant.ai/
- group: agent
  href: https://artifacts.apis.io/pennant/llms/pennant-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pennant-llms.txt
- group: auth
  href: https://artifacts.apis.io/pennant/well-known/pennant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pennant-security.txt
- group: auth
  href: https://artifacts.apis.io/pennant/well-known/pennant-getpennant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pennant-getpennant-security.txt
- group: agent
  href: https://artifacts.apis.io/pennant/well-known/pennant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pennant-well-known.yml
- group: other
  href: https://artifacts.apis.io/pennant/hosts/pennant-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pennant-hosts.yml
- group: other
  href: https://artifacts.apis.io/pennant/vendors/pennant-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pennant-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getpennant.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.getpennant.ai/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.getpennant.ai/team
- group: auth
  href: https://artifacts.apis.io/pennant/security/pennant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pennant-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pennant/security/pennant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pennant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pennant/security/pennant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pennant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getpennant.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pennant-ai
- group: start
  title: ''
  type: Login
  url: https://www.getpennant.ai/auth/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getpennant.ai/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getpennant.ai/legal/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.getpennant.ai/legal/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.getpennant.ai/legal/dpa
coverage:
  checked: '2026-12-23'
  detail: Pennant sells a demo-led proxy-voting SaaS whose only API is the internal one behind its web app at www.getpennant.ai (named only as bug-disclosure scope on /security); its 43-URL sitemap and llms.txt list no docs, reference, pricing or developer pages, api.getpennant.ai answers 522, and its GitHub org has no public repositories.
  evidence:
  - status: 200
    url: https://www.getpennant.ai
  - status: 200
    url: https://www.getpennant.ai/sitemap.xml
  - status: 200
    url: https://www.getpennant.ai/llms.txt
  - status: 200
    url: https://www.getpennant.ai/security
  - status: 522
    url: https://api.getpennant.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pennant offers a unified platform for institutional investors to analyze, coordinate, and execute proxy voting and corporate governance stewardship. The service provides governance‑risk surfacing, policy‑aligned recommendations, audit trails, and automation of filing exports for compliance teams. It enables portfolio managers to align voting with fund strategy and gives governance and stewardship teams tools to monitor proposals, track live filings, and apply custom voting policies at scale.
image: https://getpennant.ai/opengraph-image.png?opengraph-image.0qb7fuim8fdrn.png
layout: provider
modified: '2026-12-23'
name: Pennant
nav: Providers
network: true
overview: Pennant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Governance, Proxy Voting, Stewardship, Institutional Investors, and Compliance.
plans:
- name: Pennant Plans Pricing
  plan_count: 0
  slug: pennant-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Pennant Rate Limits
  slug: pennant-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 16.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pennant Domain Security
  slug: pennant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pennant Vulnerability Disclosure
  slug: pennant-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pennant Trust Center
  slug: pennant-trust-center
  summary_line: SOC 2
slug: pennant
tags:
- Governance
- Proxy Voting
- Stewardship
- Institutional Investors
- Compliance
website: https://www.getpennant.ai
---
