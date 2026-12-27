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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.oneleet.com/argon-ai
- group: auth
  href: https://artifacts.apis.io/argon-ai-inc/security/argon-ai-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/argon-ai-inc-trust-center.yml
- group: other
  href: https://artifacts.apis.io/argon-ai-inc/hosts/argon-ai-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/argon-ai-inc-hosts.yml
- group: build
  href: https://artifacts.apis.io/argon-ai-inc/integrations/argon-ai-inc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/argon-ai-inc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/argon-ai-inc/vendors/argon-ai-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/argon-ai-inc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/argon-ai-inc/security/argon-ai-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/argon-ai-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.argon-ai.com/
- group: company
  title: ''
  type: Blog
  url: https://argon-ai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://argon-ai.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://argon-ai.com/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://app.argon-ai.com/sign-in/
- group: operate
  title: ''
  type: Support
  url: https://argon-ai.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/argon-ai/
coverage:
  checked: '2026-12-09'
  detail: Argon sells its life-sciences AI workspace only through Contact Sales and a hosted app at app.argon-ai.com (sign-in only); api./docs./developers.argon-ai.com do not resolve and no OpenAPI, MCP, GraphQL, SDK or developer docs are published.
  evidence:
  - status: 200
    url: https://www.argon-ai.com/
  - status: 200
    url: https://app.argon-ai.com/
  - status: 404
    url: https://argon-ai.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Argon AI, Inc. (Argon) is a Y Combinator-backed company building an AI-native workspace for life sciences: clinical and commercial pharma, biotech and consulting teams use it to search a unified knowledge base of medical literature, company and asset data and sell-side analyst research, transcribe and analyze primary market research interviews, and connect internal sources such as Snowflake, SharePoint, Box and Veeva. Argon is sold through sales and runs as a hosted web app; it publishes no public API, developer documentation or SDK.'
image: https://cdn.sanity.io/images/epb5ubmc/production/ae2bb64d379d13975fc991591016db91e405111d-1200x630.jpg?w=1200&h=630
layout: provider
modified: '2026-12-09'
name: Argon AI
nav: Providers
network: true
overview: 'Argon AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Life Sciences, Pharma, and Knowledge Management.


  Argon AI''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Argon AI Plans Pricing
  plan_count: 0
  slug: argon-ai-inc-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Argon AI Rate Limits
  slug: argon-ai-inc-rate-limits
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.11
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Argon AI Domain Security
  slug: argon-ai-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Argon AI Trust Center
  slug: argon-ai-inc-trust-center
  summary_line: SOC 2 Type 2
slug: argon-ai-inc
tags:
- Company
- Artificial Intelligence
- Life Sciences
- Pharma
- Knowledge Management
- Market Research
website: https://www.argon-ai.com/
---
