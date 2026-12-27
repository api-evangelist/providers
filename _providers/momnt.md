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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Momnt Agentic Access
  operation_count: 1
  slug: momnt-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://app.momnt.com
  baseurl_source: declared
  description: The Sponsor API from Momnt, for sponsor.
  name: Momnt Sponsor API
  slug: momnt-sponsor-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/momnt/agentic-access/momnt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/momnt-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/momnt/rules/momnt-rules.yml
  title: ''
  type: Spectral
  url: rules/momnt-rules.yml
- group: agent
  href: https://artifacts.apis.io/momnt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/momnt/errors/momnt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/momnt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/momnt/conformance/momnt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/momnt-conformance.yml
- group: other
  href: https://artifacts.apis.io/momnt/a2a/momnt-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/momnt-a2a.yml
- group: agent
  href: https://artifacts.apis.io/momnt/well-known/momnt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/momnt-well-known.yml
- group: other
  href: https://artifacts.apis.io/momnt/hosts/momnt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/momnt-hosts.yml
- group: other
  href: https://artifacts.apis.io/momnt/vendors/momnt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/momnt-vendors.yml
- group: auth
  href: https://artifacts.apis.io/momnt/security/momnt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/momnt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.momnt.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.momnt.com/developer-resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.momnt.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.momnt.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.momnt.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.momnt.com/contact-us
created: '2026-12-16'
description: Momnt Technologies, Inc. is a fintech platform that provides simple, fast, and affordable financing solutions for merchants and consumers. It enables merchants to integrate financing into sales, offering customers affordable payment options, while supporting lenders and partners through a digital loan servicing ecosystem.
image: https://cdn.prod.website-files.com/651190febd82bc169d04d8a1/65141ca8393f30f4cbd0bf66_Open%20Graph%20Image.webp
layout: provider
modified: '2026-12-16'
name: Momnt
nav: Providers
network: true
overview: 'Momnt publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Sponsor API. Tagged areas include Fintech, Financing, Merchant Services, and Consumer Loans.


  The Momnt catalog on APIs.io includes 1 Spectral governance ruleset.


  Momnt''s developer surface includes documentation, engineering blog, support, and 13 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Momnt API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: momnt-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.89
      facet: regulatory
      mean: 19.5
      score: 13.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.3
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 18.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Momnt Domain Security
  slug: momnt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: momnt
tags:
- Fintech
- Financing
- Merchant Services
- Consumer Loans
website: https://www.momnt.com
---
