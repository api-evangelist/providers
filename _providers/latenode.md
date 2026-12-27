---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: verified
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Latenode''s low-code automation platform for building AI workflows with prebuilt SaaS integrations and access to multiple AI models. Latenode provides webhook trigger and action nodes and a JavaScript '
  name: Latenode
  slug: latenode
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/latenode/plans/latenode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/latenode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/latenode/rate-limits/latenode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/latenode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/latenode/finops/latenode-finops.yml
  title: ''
  type: FinOps
  url: finops/latenode-finops.yml
- group: auth
  href: https://artifacts.apis.io/latenode/security/latenode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latenode-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/latenode-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/latenode-com
- group: company
  title: ''
  type: Website
  url: https://latenode.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.latenode.com/
- group: company
  title: ''
  type: Blog
  url: https://latenode.com/blog
- group: operate
  title: ''
  type: Community
  url: https://community.latenode.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latenode.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latenode.com/terms-conditions
- group: build
  title: ''
  type: Integrations
  url: https://latenode.com/integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/latenode-com/skills
created: '2026-03-16'
description: Latenode is an enterprise-grade low-code integration and AI automation platform with prebuilt SaaS integrations and native access to top-tier LLMs. It combines the ease of no-code tools with the flexibility of low-code development for building automated workflows. Latenode supports inbound webhooks and JavaScript-based custom logic within scenarios but does not currently publish a public OpenAPI specification for an external REST API.
finops:
- has_sources: false
  method: generated
  name: Latenode Finops
  primary_unit: request
  service_category: API
  slug: latenode-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/latenode.png
layout: provider
modified: '2026-04-28'
name: Latenode
nav: Providers
network: true
overview: 'Latenode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, AI Workflows, Automation, Integration, and Low-Code.


  Latenode''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Latenode Plans Pricing
  plan_count: 3
  slug: latenode-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: Latenode Rate Limits
  slug: latenode-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latenode/latenode-2026-06-20T184324.png
security:
- kind: domain-security
  name: Latenode Domain Security
  slug: latenode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: latenode
tags:
- Artificial Intelligence
- AI Workflows
- Automation
- Integration
- Low-Code
- No-Code
- Webhook
website: https://latenode.com
---
