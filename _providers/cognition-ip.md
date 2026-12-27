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
- description: Cognition IP offers an API platform for managing intellectual property assets, but no public machine‑readable contract was found.
  name: Cognition IP API
  slug: cognition-ip-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/cognition-ip/hosts/cognition-ip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cognition-ip-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cognitionip.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cognitionip.com/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://www.cognitionip.com/team/
- group: company
  title: ''
  type: Blog
  url: https://www.cognitionip.com/blog/
- group: auth
  href: https://artifacts.apis.io/cognition-ip/security/cognition-ip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognition-ip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cognitionip.com
created: '2026-12-14'
description: Cognition IP provides a platform that enables organizations to capture, manage, and protect intellectual property assets through advanced AI-driven analysis and secure storage. Their solutions help companies identify valuable patents, trade secrets, and research data, offering tools for valuation, licensing, and compliance. By integrating with existing enterprise workflows, Cognition IP aims to streamline IP lifecycle management, reduce risk of infringement, and accelerate innovation across industries.
layout: provider
modified: '2026-12-14'
name: Cognition IP
nav: Providers
network: true
overview: 'Cognition IP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Intellectual Property, Patent-Management, and Enterprise Software.


  Cognition IP''s developer surface includes pricing, engineering blog, and 5 more developer resources.'
plans:
- name: Cognition IP Plans Pricing
  plan_count: 0
  slug: cognition-ip-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 15.1
      score: 4.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cognition IP Domain Security
  slug: cognition-ip-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cognition-ip
tags:
- Company
- Artificial Intelligence
- Intellectual Property
- Patent-Management
- Enterprise Software
website: https://www.cognitionip.com
---
