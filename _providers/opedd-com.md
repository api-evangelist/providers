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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Opedd Agentic Access
  operation_count: 1
  slug: opedd-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.opedd.com
  baseurl_source: declared
  description: The Agent Answer API from Opedd — 1 operation(s) for agent answer.
  name: Opedd Agent Answer API
  slug: opedd-com-agent-answer-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/opedd-com/agentic-access/opedd-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opedd-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/opedd-com/rules/opedd-com-rules.yml
  title: ''
  type: Spectral
  url: rules/opedd-com-rules.yml
- group: design
  href: https://artifacts.apis.io/opedd-com/errors/opedd-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opedd-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opedd-com/conformance/opedd-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opedd-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opedd-com/llms/opedd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opedd-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/opedd-com/well-known/opedd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opedd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/opedd-com/hosts/opedd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opedd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/opedd-com/vendors/opedd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opedd-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/opedd-com/packages/opedd-com-packages.yml
  title: ''
  type: SDKs
  url: packages/opedd-com-packages.yml
- group: build
  href: https://artifacts.apis.io/opedd-com/packages/opedd-com-packages.yml
  title: ''
  type: Packages
  url: packages/opedd-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://opedd.com/trust
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Opedd
- group: docs
  title: ''
  type: APIReference
  url: https://docs.opedd.com/
- group: auth
  href: https://artifacts.apis.io/opedd-com/security/opedd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opedd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opedd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opedd.com
- group: company
  title: ''
  type: Blog
  url: https://opedd.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://opedd.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opedd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opedd.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://opedd.com/support
created: '2026-11-19'
description: Opedd Ltd provides licensing infrastructure that connects publishers with AI tools and services. Publishers can offer their content through platforms like Substack, Beehiiv, Ghost, or directly via the Opedd API, setting their own pricing and terms. AI products and research teams can license this content on a per‑answer, subscription, or full‑download basis, with usage tracked and payments automated. The platform handles contracts, delivery, compliance verification, and payouts, offering a free‑to‑join model with no upfront costs or minimum commitments. Opedd aims to create a fair marketplace for content creators and AI developers alike.
image: https://opedd.com/og-image.png?v=4
layout: provider
modified: '2026-11-19'
name: Opedd
nav: Providers
network: true
overview: 'Opedd publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent Answer API. Tagged areas include Company, Artificial Intelligence, Licensing, Content, and Marketplace.


  The Opedd catalog on APIs.io includes 1 Spectral governance ruleset.


  Opedd''s developer surface includes API reference, documentation, engineering blog, pricing, support, and 16 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Opedd API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: opedd-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.22
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Opedd Domain Security
  slug: opedd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opedd-com
tags:
- Company
- Artificial Intelligence
- Licensing
- Content
- Marketplace
website: https://opedd.com/
---
