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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://benchiq.com/press
- group: auth
  href: https://artifacts.apis.io/bench-iq/security/bench-iq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bench-iq-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.benchiq.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bench-iq/security/bench-iq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bench-iq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bench-iq/security/bench-iq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bench-iq-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.benchiq.com
- group: company
  title: ''
  type: About
  url: https://www.benchiq.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.benchiq.com/careers
- group: company
  title: ''
  type: Press
  url: https://www.benchiq.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benchiq.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.benchiq.com
- group: other
  href: https://artifacts.apis.io/bench-iq/privacy/bench-iq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bench-iq-privacy-policy.yml
created: '2026-07-17'
description: Bench IQ is a legal technology company building an AI-powered judicial intelligence platform that analyzes how individual judges reason and rule. Rather than limiting analysis to the roughly 3% of matters that produce written opinions, Bench IQ studies the reasoning behind all of a judge's rulings so litigators can anticipate decisions, craft stronger arguments, and shape case strategy. Founded by the team behind ROSS Intelligence — CEO Jimoh Ovbiagele and CTO Maxim Isakov — together with former Kirkland & Ellis restructuring partner Jeffrey Gettleman, the company says four of the top five AmLaw 100 firms rely on its analysis. It is backed by Battery Ventures, Inovia Capital, and Haystack, along with leading law firms including Wilson Sonsini Goodrich & Rosati, Fenwick & West, and Cooley.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bench-iq.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.benchiq.com over HTTP.
  name: Bench IQ MCP Server
  slug: bench-iq
modified: '2026-10-06'
name: Bench IQ
nav: Providers
network: true
overview: 'Bench IQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and Judicial Analytics.


  Bench IQ''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 12.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.9
  coverage:
    artifact_dirs: 6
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
    discoverability: 53.3
    operational_transparency: 9.5
  previous_composite: 13.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bench-iq/bench-iq-2026-07-25T202725.png
security:
- kind: domain-security
  name: Bench IQ Domain Security
  slug: bench-iq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bench IQ Vulnerability Disclosure
  slug: bench-iq-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Bench IQ Trust Center
  slug: bench-iq-trust-center
  summary_line: trust center published
slug: bench-iq
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- Judicial Analytics
- Litigation
- Legal Research
website: https://www.benchiq.com
---
