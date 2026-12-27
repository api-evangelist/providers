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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/girlboss/security/girlboss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/girlboss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://girlboss.com
- group: start
  title: ''
  type: Login
  url: https://girlboss.com/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://girlboss.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://girlboss.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/girlboss/llms/girlboss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/girlboss-llms.txt
- group: agent
  href: https://artifacts.apis.io/girlboss/well-known/girlboss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/girlboss-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/girlboss/terms/girlboss-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/girlboss-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/girlboss/privacy/girlboss-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/girlboss-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/girlboss/eligibility/girlboss-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/girlboss-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/girlboss/data-license/girlboss-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/girlboss-data-license.yml
created: '2026-07-17'
description: 'Girlboss is a community and media brand for ambitious women, positioned as a navigator for the future of work — created to spark the thrill of possibility and to inspire and inform so members can find success on their own terms. Founded by Sophia Amoruso (author of #GIRLBOSS and founder of Nasty Gal), Girlboss grew from editorial content, newsletters, and the Girlboss Rally events into a community brand. Today girlboss.com runs as a Shopify-hosted storefront and brand site. Girlboss was surfaced as a portfolio company of Lightspeed Venture Partners; it publishes no first-party developer API, so this profile captures its public web, policy, and agent-facing (llms.txt / well-known) surface rather than an API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/girlboss.png
layout: provider
mcp_servers:
- description: Remote MCP server at girlboss.com over HTTP; 13 tools listed.
  name: Girlboss MCP Server
  slug: girlboss
modified: '2026-07-19'
name: Girlboss
nav: Providers
network: true
overview: Girlboss is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Community, E-Commerce, and Retail.
random_paper: 29
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 13.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/girlboss/girlboss-2026-08-07T165721.png
security:
- kind: domain-security
  name: Girlboss Domain Security
  slug: girlboss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: girlboss
tags:
- Company
- Media
- Community
- E-Commerce
- Retail
- Women
- Careers
- Shopify
website: https://girlboss.com
---
