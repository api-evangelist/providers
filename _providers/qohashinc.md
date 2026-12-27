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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qohashinc/llms/qohashinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qohashinc-llms.txt
- group: auth
  href: https://artifacts.apis.io/qohashinc/well-known/qohashinc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qohashinc-security.txt
- group: agent
  href: https://artifacts.apis.io/qohashinc/well-known/qohashinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qohashinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/qohashinc/hosts/qohashinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qohashinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/qohashinc/vendors/qohashinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qohashinc-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.qohash.com/
- group: start
  title: ''
  type: SignUp
  url: https://qohash.com/partnerships/register-an-opportunity/
- group: auth
  title: ''
  type: Security
  url: https://qohash.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://qohash.com/resources/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qohash
- group: auth
  href: https://artifacts.apis.io/qohashinc/security/qohashinc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qohashinc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qohashinc/security/qohashinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qohashinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qohash.com
- group: company
  title: ''
  type: Blog
  url: https://qohash.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qohash.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qohash.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://support.qohash.com/
- group: operate
  title: ''
  type: Contact
  url: https://qohash.com/contact/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://support.qohash.com/mcp
  - status: 200
    url: https://qohash.com
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Qohashinc delivers AI‑driven data security and monitoring solutions for enterprises. Its platform discovers, classifies, and remediates sensitive data across all sources, reduces unstructured data risk, accelerates DLP programs, and provides compliance evidence. By leveraging advanced AI search and automated workflows, Qohash helps organizations achieve continuous risk visibility without moving data, ensuring privacy and regulatory adherence.
layout: provider
modified: '2026-12-20'
name: Qohashinc
nav: Providers
network: true
overview: 'Qohashinc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Security, Artificial Intelligence, Compliance, and Enterprise.


  Qohashinc''s developer surface includes signup flow, engineering blog, support, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 16.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qohashinc Domain Security
  slug: qohashinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Qohashinc Vulnerability Disclosure
  slug: qohashinc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: qohashinc
tags:
- Company
- Data Security
- Artificial Intelligence
- Compliance
- Enterprise
website: https://qohash.com
---
