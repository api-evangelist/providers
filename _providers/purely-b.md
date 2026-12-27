---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://purelyb.com/blogs/be-blog-1
- group: company
  title: ''
  type: BlogRSS
  url: https://purelyb.com/blogs/be-blog-1.atom
- group: company
  title: ''
  type: Website
  url: https://purelyb.com
- group: agent
  href: https://artifacts.apis.io/purely-b/mcp/purely-b-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/purely-b-mcp.yml
- group: auth
  href: https://artifacts.apis.io/purely-b/authentication/purely-b-authentication.yml
  title: ''
  type: Authentication
  url: authentication/purely-b-authentication.yml
- group: design
  href: https://artifacts.apis.io/purely-b/conventions/purely-b-conventions.yml
  title: ''
  type: Conventions
  url: conventions/purely-b-conventions.yml
- group: agent
  href: https://artifacts.apis.io/purely-b/well-known/purely-b-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/purely-b-well-known.yml
- group: agent
  href: https://artifacts.apis.io/purely-b/llms/purely-b-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/purely-b-llms.txt
- group: auth
  href: https://artifacts.apis.io/purely-b/security/purely-b-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/purely-b-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://purelyb.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://purelyb.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/purely-b/terms/purely-b-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/purely-b-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/purely-b/privacy/purely-b-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/purely-b-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/purely-b/eligibility/purely-b-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/purely-b-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/purely-b/data-license/purely-b-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/purely-b-data-license.yml
created: '2026-07-17'
description: 'PurelyB is a natural superfood and wellness brand founded by Raja Jesrina Arshad, rooted in ancestral Asian health traditions and selling halal-certified, vegan, gluten-free herbal supplements (Pegaga, Tiger Milk Mushroom, Manjakani, Super Immune-C and a SuperKids line) direct to consumers across Malaysia and Singapore. The storefront runs on Shopify and exposes a standards-based agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile with a hosted MCP shopping server, Shopify Customer Account OAuth/OIDC, and a published llms.txt for AI shopping agents. Surfaced as a 500 Global portfolio company and enriched from its public developer/agent surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/purely-b.png
layout: provider
mcp_servers:
- description: PurelyB is a Shopify storefront that exposes a hosted, remote MCP server via the Universal Commerce Protocol (UCP, ucp.dev) for agent-driven commerce. The server implements the dev.ucp.shopping servic
  name: PurelyB Shopping (UCP)
  slug: purelyb-shopping-ucp
modified: '2026-10-06'
name: Purely B
nav: Providers
network: true
overview: 'Purely B is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wellness, E-Commerce, Supplements, and Shopify.


  Purely B''s developer surface includes engineering blog, authentication, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 14.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 14.0
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/purely-b/purely-b-2026-09-02T152348.png
security:
- kind: authentication
  name: Purely B Authentication
  slug: purely-b-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Purely B Domain Security
  slug: purely-b-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: purely-b
tags:
- Company
- Wellness
- E-Commerce
- Supplements
- Shopify
- Agentic Commerce
- MCP
website: https://purelyb.com
---
