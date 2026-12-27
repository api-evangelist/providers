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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/autoresearch-inc/well-known/autoresearch-inc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autoresearch-inc-security.txt
- group: agent
  href: https://artifacts.apis.io/autoresearch-inc/well-known/autoresearch-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoresearch-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoresearch-inc/hosts/autoresearch-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoresearch-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoresearch-inc/vendors/autoresearch-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoresearch-inc-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://autoresearch.inc/security
- group: auth
  href: https://artifacts.apis.io/autoresearch-inc/security/autoresearch-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autoresearch-inc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/autoresearch-inc/security/autoresearch-inc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autoresearch-inc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autoresearch-inc/security/autoresearch-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoresearch-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoresearch.inc
- group: company
  title: ''
  type: Blog
  url: https://autoresearch.inc/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autoresearch.inc/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autoresearch.inc/terms
- group: company
  title: ''
  type: Careers
  url: https://autoresearch.inc/careers
- group: other
  title: ''
  type: Subprocessors
  url: https://autoresearch.inc/subprocessors
coverage:
  checked: '2026-12-09'
  detail: 'Autoresearch, Inc. (autoresearch.inc, with hiloop.ai redirecting to it) publishes only marketing, careers, legal, security and sub-processor pages: /docs, /api and /pricing return 404, its sitemap lists no developer pages, api.autoresearch.inc does not resolve, and its GitHub org Autoresearch-Inc has no public repositories.'
  evidence:
  - status: 200
    url: https://autoresearch.inc/sitemap-0.xml
  - status: 404
    url: https://autoresearch.inc/docs
  - status: 404
    url: https://autoresearch.inc/api
  - status: 404
    url: https://autoresearch.inc/pricing
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Autoresearch, Inc. is a Y Combinator-backed San Francisco company that proves properties of real software with agents and machine-checked proofs: agents draft specifications and proofs from a program''s machine code and the Lean theorem prover checks them. Its platform runs research workloads and experiments on customer data in isolated sandboxes, offered as a self-serve tier and under enterprise agreements. The company also operates the hiloop.ai domain, which redirects to autoresearch.inc, and publishes a Vanta trust center there. It publishes no public API, developer documentation or SDK.'
image: https://autoresearch.inc/og/default.png
layout: provider
modified: '2026-12-09'
name: Autoresearch, Inc.
nav: Providers
network: true
overview: 'Autoresearch, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Formal Verification, Theorem Proving, AI Agents, and Software Security.


  Autoresearch, Inc.''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Autoresearch, Inc. Plans Pricing
  plan_count: 0
  slug: autoresearch-inc-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Autoresearch, Inc. Rate Limits
  slug: autoresearch-inc-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Autoresearch, Inc. Domain Security
  slug: autoresearch-inc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Autoresearch, Inc. Vulnerability Disclosure
  slug: autoresearch-inc-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Autoresearch, Inc. Trust Center
  slug: autoresearch-inc-trust-center
  summary_line: trust center published
slug: autoresearch-inc
tags:
- Company
- Formal Verification
- Theorem Proving
- AI Agents
- Software Security
- Lean
website: https://autoresearch.inc
---
