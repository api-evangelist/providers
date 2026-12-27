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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides AI visibility services for B2B software companies, offering pricing plans and integration with WordPress, Webflow, GitHub, and GA4.
  name: Organicus AI API
  slug: organicus-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/organicus-ai/plans/organicus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/organicus-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/organicus-ai/changelog/organicus-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/organicus-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/organicus-ai/conformance/organicus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/organicus-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/organicus-ai/llms/organicus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/organicus-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/organicus-ai/well-known/organicus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/organicus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/organicus-ai/hosts/organicus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/organicus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/organicus-ai/vendors/organicus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/organicus-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://organicus.ai/changelog
- group: auth
  href: https://artifacts.apis.io/organicus-ai/security/organicus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/organicus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://organicus.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://organicus.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://organicus.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://organicus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://organicus.ai/privacy
coverage:
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://organicus.ai/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Organicus AI provides AI visibility services for B2B software companies. They create, approve, and publish AI‑generated content such as comparison pages, site fixes, and articles that help buyers discover and name the company in AI chat responses. Their platform offers a free site analysis, pricing plans, and integration with WordPress, aiming to improve organic AI‑driven traffic and brand recognition.
image: https://organicus.ai/opengraph-image
layout: provider
modified: '2026-11-20'
name: Organicus AI
nav: Providers
network: true
overview: 'Organicus AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, B2B, Content, and SEO.


  Organicus AI''s developer surface includes changelog, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Organicus AI Plans Pricing
  plan_count: 2
  slug: organicus-ai-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.11
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 20.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Organicus AI Domain Security
  slug: organicus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: organicus-ai
tags:
- Artificial Intelligence
- Marketing
- B2B
- Content
- SEO
- Company
website: https://organicus.ai/
---
