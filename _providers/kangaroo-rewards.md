---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 4
  name: Kangaroo Rewards Agentic Access
  operation_count: 161
  slug: kangaroo-rewards-agentic-access
  summary_line: 161 operations · 78 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.kangaroorewards.com/
  baseurl_source: declared
  description: The core API from Kangaroo Rewards — 159 operation(s) for core.
  name: Kangaroo Rewards Core API
  slug: kangaroo-rewards-core-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/kangaroo-rewards/capabilities/kangaroo-rewards-capability-edges.yml
  title: Kangaroo Rewards Business Capability Map
  type: CapabilityMap
  url: capabilities/kangaroo-rewards-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kangaroo-rewards/agentic-access/kangaroo-rewards-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kangaroo-rewards-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kangaroo-rewards/plans/kangaroo-rewards-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kangaroo-rewards-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kangaroo-rewards/rules/kangaroo-rewards-rules.yml
  title: ''
  type: Spectral
  url: rules/kangaroo-rewards-rules.yml
- group: design
  href: https://artifacts.apis.io/kangaroo-rewards/conformance/kangaroo-rewards-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kangaroo-rewards-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kangaroo-rewards/llms/kangaroo-rewards-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kangaroo-rewards-llms.txt
- group: agent
  href: https://artifacts.apis.io/kangaroo-rewards/well-known/kangaroo-rewards-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kangaroo-rewards-well-known.yml
- group: other
  href: https://artifacts.apis.io/kangaroo-rewards/hosts/kangaroo-rewards-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kangaroo-rewards-hosts.yml
- group: build
  href: https://artifacts.apis.io/kangaroo-rewards/packages/kangaroo-rewards-packages.yml
  title: ''
  type: SDKs
  url: packages/kangaroo-rewards-packages.yml
- group: build
  href: https://artifacts.apis.io/kangaroo-rewards/packages/kangaroo-rewards-packages.yml
  title: ''
  type: Packages
  url: packages/kangaroo-rewards-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loyalty.kangaroorewards.com/terms-of-use/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kangaroorewards.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loyalty.kangaroorewards.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://loyalty.kangaroorewards.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.kangaroorewards.com/upload/media/api-license-agreement.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kangaroorewards
- group: auth
  href: https://artifacts.apis.io/kangaroo-rewards/security/kangaroo-rewards-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kangaroo-rewards-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kangaroorewards.com
- group: docs
  title: ''
  type: Documentation
  url: https://loyalty.kangaroorewards.com/
- group: docs
  title: ''
  type: APIReference
  url: https://loyalty.kangaroorewards.com/api/
- group: commercial
  href: https://artifacts.apis.io/kangaroo-rewards/terms/kangaroo-rewards-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kangaroo-rewards-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kangaroo-rewards/privacy/kangaroo-rewards-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kangaroo-rewards-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kangaroo-rewards/eligibility/kangaroo-rewards-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kangaroo-rewards-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kangaroo-rewards/data-license/kangaroo-rewards-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kangaroo-rewards-data-license.yml
created: '2026-10-13'
description: Kangaroo Rewards provides a comprehensive loyalty and rewards platform for businesses across various industries, offering tools such as loyalty management, email & SMS marketing, omnichannel campaigns, geofencing, gamification, QR code scanning, and workflow automation. Their solution integrates with major e‑commerce and POS systems like Shopify, WooCommerce, BigCommerce, and Lightspeed, enabling businesses to acquire, retain, and engage customers through personalized rewards and automated marketing. The platform also offers a white‑label app and loyalty tablet for seamless in‑store experiences, backed by robust reporting and seamless integrations.
image: https://loyalty.kangaroorewards.com/wp-content/uploads/2025/07/9E3673A8-2DA6-4EE2-9738-1654094C88D2.png
layout: provider
modified: '2026-10-13'
name: Kangaroo Rewards
nav: Providers
network: true
overview: 'Kangaroo Rewards publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API: Core API. Tagged areas include Company, Loyalty, Marketing, Software-as-a-Service, and Rewards.


  The Kangaroo Rewards catalog on APIs.io includes 1 Spectral governance ruleset.


  Kangaroo Rewards'' developer surface includes pricing, documentation, API reference, and 21 more developer resources.'
plans:
- name: Kangaroo Rewards Plans Pricing
  plan_count: 4
  slug: kangaroo-rewards-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Kangaroo Rewards API Rules
  rule_count: 6
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 1
  slug: kangaroo-rewards-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.03
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 30.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 38.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kangaroo-rewards/kangaroo-rewards-2026-11-03T134308.png
security:
- kind: domain-security
  name: Kangaroo Rewards Domain Security
  slug: kangaroo-rewards-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kangaroo-rewards
tags:
- Company
- Loyalty
- Marketing
- Software-as-a-Service
- Rewards
website: https://www.kangaroorewards.com
---
