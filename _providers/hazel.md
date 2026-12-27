---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.hazelai.com/security
- group: design
  href: https://artifacts.apis.io/hazel/lifecycle/hazel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hazel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hazel/conformance/hazel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hazel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hazel/mcp/hazel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hazel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hazel/well-known/hazel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hazel-well-known.yml
- group: other
  href: https://artifacts.apis.io/hazel/hosts/hazel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hazel-hosts.yml
- group: other
  href: https://artifacts.apis.io/hazel/vendors/hazel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hazel-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hazelai.com/
- group: company
  title: ''
  type: Website
  url: https://www.hazelai.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.hazelai.com/about/our-story
- group: other
  title: ''
  type: Leadership
  url: https://www.hazelai.com/about/team
- group: company
  title: ''
  type: Newsroom
  url: https://www.hazelai.com/about/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hazelai.com/who-we-serve/pricing-faqs
- group: auth
  title: ''
  type: Security
  url: https://www.hazelai.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hazelai.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hazelai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hazelai.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.hazelai.com/book-a-demo
- group: auth
  href: https://artifacts.apis.io/hazel/security/hazel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hazel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hazel/security/hazel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hazel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hazel/security/hazel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hazel-domain-security.yml
created: '2026-12-16'
description: Hazel AI (Hazel AI Technologies, a Y Combinator-backed company) builds an AI platform for public procurement that helps local, state and federal government agencies run faster, fully compliant procurements from solicitation to award. Its modules cover scope review, solicitation document building, a vendor directory, response evaluations, sourcing method selection and spend visibility. Hazel does not publish a public developer API; its documentation site at docs.hazelai.com requires a customer login.
image: https://www.hazelai.com/og-image.png
layout: provider
mcp_servers:
- description: Remote documentation MCP server ("Docs MCP — Search and retrieve documentation") served by Hazel AI's Mintlify-hosted docs site at docs.hazelai.com. It is a docs-search/feedback surface, not a product
  name: Hazel AI Docs MCP
  slug: hazel-ai-docs-mcp
modified: '2026-12-16'
name: Hazel AI
nav: Providers
network: true
overview: 'Hazel AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Public Procurement, Artificial Intelligence, and GovTech.


  Hazel AI''s developer surface includes documentation, pricing, and 19 more developer resources.'
plans:
- name: Hazel AI Plans Pricing
  plan_count: 0
  slug: hazel-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Hazel AI Rate Limits
  slug: hazel-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.3
      score: 34.9
      weight: 0.15
    base: 20.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hazel AI Domain Security
  slug: hazel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hazel AI Vulnerability Disclosure
  slug: hazel-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Hazel AI Trust Center
  slug: hazel-trust-center
  summary_line: SOC 2
slug: hazel
tags:
- Company
- Government
- Public Procurement
- Artificial Intelligence
- GovTech
- Procurement
- Compliance
website: https://www.hazelai.com/
---
