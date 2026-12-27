---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 12.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server implementing the Universal Commerce Protocol for the Ourself store, run by Shopify on the store host. Agents discover tools anonymously and use them to search the '
  name: Ourself Universal Commerce MCP
  slug: ourself-ucp-mcp
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/ourself/integrations/ourself-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ourself-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/ourself/rate-limits/ourself-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ourself-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ourself/conventions/ourself-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ourself-conventions.yml
- group: design
  href: https://artifacts.apis.io/ourself/conventions/ourself-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ourself-conventions.yml
- group: design
  href: https://artifacts.apis.io/ourself/conformance/ourself-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ourself-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ourself/llms/ourself-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ourself-llms.txt
- group: agent
  href: https://artifacts.apis.io/ourself/well-known/ourself-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ourself-well-known.yml
- group: other
  href: https://artifacts.apis.io/ourself/hosts/ourself-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ourself-hosts.yml
- group: other
  href: https://artifacts.apis.io/ourself/vendors/ourself-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ourself-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ourself/security/ourself-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ourself-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ourself.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ourself.com/agents.md
- group: company
  title: ''
  type: Blog
  url: https://www.ourself.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.ourself.com/pages/faq-contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ourself.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ourself.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ourself/
created: '2026-12-23'
description: 'Ourself is a US skincare company (backed by First Round Capital) that sells science-built topical treatments for lines and wrinkles, lips, dryness, pigmentation and volume loss, built on its patented Tiered-Release Vesicles delivery technology, direct to consumers and through clinician providers. Its Shopify-hosted store at ourself.com exposes an agent shopping surface: an llms.txt agent guide, a Universal Commerce Protocol profile, and a remote MCP server for product search, carts and checkout.'
image: https://cdn.shopify.com/s/files/1/0571/4975/1474/files/logo.png?height=628&pad_color=fff&v=1627580824&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at www.ourself.com; 15 tools listed.
  name: Ourself MCP servers
  slug: universal-commerce
modified: '2026-12-23'
name: Ourself
nav: Providers
network: true
overview: 'Ourself is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Skincare, Beauty, E-Commerce, and Direct to Consumer.


  Ourself''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Ourself Plans Pricing
  plan_count: 0
  slug: ourself-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Ourself Rate Limits
  slug: ourself-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ourself Domain Security
  slug: ourself-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ourself
tags:
- Company
- Skincare
- Beauty
- E-Commerce
- Direct to Consumer
- MCP
- Universal Commerce Protocol
- Agentic Commerce
website: https://www.ourself.com/
---
