---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, no authentication) that lets AI assistants find personalized gift ideas for a person, occasion and budget, check a gift idea, find gifts for a hobbyist or a list of
  name: Gift Genius MCP Server
  slug: gift-genius-mcp-server
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/giftgenius-io/rate-limits/giftgenius-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/giftgenius-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/giftgenius-io/plans/giftgenius-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giftgenius-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/giftgenius-io/conventions/giftgenius-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/giftgenius-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/giftgenius-io/llms/giftgenius-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giftgenius-io-llms.txt
- group: other
  href: https://artifacts.apis.io/giftgenius-io/hosts/giftgenius-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/giftgenius-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/giftgenius-io/integrations/giftgenius-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/giftgenius-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/giftgenius-io/vendors/giftgenius-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/giftgenius-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/giftgenius-io/security/giftgenius-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giftgenius-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.giftgenius.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.giftgenius.io/assistant-app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.giftgenius.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.giftgenius.io/terms-of-service
- group: company
  title: ''
  type: About
  url: https://www.giftgenius.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.giftgenius.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.giftgenius.io/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.giftgenius.io/privacy-policy
created: '2026-12-25'
description: Gift Genius is an independent, free AI gift finder run from the United States by ReillyBuilt and online since 2023. It writes personalized gift ideas from a few details about the recipient using Anthropic's Claude, publishes hand-picked gift guides by holiday, relationship, hobby and age, and runs free tools such as a Secret Santa organizer and wish list builder. Developers and AI assistants reach it through a free, no-authentication remote MCP server (Streamable HTTP) listed in the official MCP Registry as io.giftgenius/gift-genius. The site is reader-supported through affiliate commissions from Amazon, Etsy, Viator and Tinggly.
image: https://www.giftgenius.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.giftgenius.io over streamable HTTP; 9 tools listed.
  name: Gift Genius MCP Server
  slug: gift-genius
modified: '2026-12-25'
name: Gift Genius
nav: Providers
network: true
overview: 'Gift Genius is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gifts, Shopping, Artificial Intelligence, and MCP.


  Gift Genius'' developer surface includes documentation and 15 more developer resources.'
plans:
- name: Gift Genius Plans Pricing
  plan_count: 1
  slug: giftgenius-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Gift Genius Rate Limits
  slug: giftgenius-io-rate-limits
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 18.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gift Genius Domain Security
  slug: giftgenius-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: giftgenius-io
tags:
- Company
- Gifts
- Shopping
- Artificial Intelligence
- MCP
- Recommendations
- E-Commerce
- Consumer
website: https://www.giftgenius.io/
---
