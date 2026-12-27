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
  href: https://artifacts.apis.io/pelico/security/pelico-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pelico-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pelico/security/pelico-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pelico-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pelico.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pelico.ai/platform
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pelico.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pelico.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pelico.ai/legal/legal-notice
- group: company
  title: ''
  type: Blog
  url: https://www.pelico.ai/resources/our-articles
- group: operate
  title: ''
  type: Support
  url: https://www.pelico.ai/contact
- group: start
  title: ''
  type: SignUp
  url: https://www.pelico.ai/contact
- group: agent
  href: https://artifacts.apis.io/pelico/llms/pelico-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pelico-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pelico/plans/pelico-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pelico-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pelico/rate-limits/pelico-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pelico-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/pelico/privacy/pelico-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pelico-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pelico/compliance/pelico-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pelico-compliance.yml
coverage:
  checked: '2026-08-17'
  detail: Pelico's platform page markets "APIs to ingest new data sources and push actions into existing enterprise systems", but there is no reference behind it — /docs, /developers, /api-docs and /pricing all 404, every conventional API subdomain (api, docs, developers, app, mcp) under pelico.ai is NXDOMAIN, and the 172-URL sitemap routes every API question to the /contact form.
  evidence:
  - status: 200
    url: https://www.pelico.ai/platform
  - status: 404
    url: https://www.pelico.ai/developers
  - status: 404
    url: https://www.pelico.ai/api-docs
  - status: 404
    url: https://www.pelico.ai/llms.txt
  - status: 404
    url: https://www.pelico.ai/.well-known/agent-card.json
  - status: 200
    url: https://www.pelico.ai/contact
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: Pelico is a manufacturing orchestration platform that bridges the execution gap between planning and real-world production. It unifies data from suppliers, production, inventory, quality, maintenance, and customers into a single operational view across multi-level BOMs and multi-plant networks. Domain-specific AI agents continuously monitor disruptions, determine upstream and downstream impact, simulate recovery options (alternates, stock transfers, resequencing), and keep cross-functional teams synchronized in real time. Pelico integrates with major ERP systems (SAP, Oracle, Infor) and cloud providers (AWS, Azure, Google Cloud), exposing APIs to ingest new data sources and push actions into existing enterprise systems. The company is SOC 2 Type II and ISO 27001:2022 certified and GDPR compliant. This profile is maintained in the API Evangelist network; Pelico is a portfolio company of General Catalyst and does not publish a public developer API, portal, or OpenAPI at this time
  — its API surface is enterprise integration only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pelico.png
layout: provider
modified: '2026-08-17'
name: Pelico
nav: Providers
network: true
overview: 'Pelico is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Supply Chain, Orchestration, and Artificial Intelligence.


  Pelico''s developer surface includes documentation, engineering blog, support, signup flow, and 11 more developer resources.'
plans:
- name: Pelico Plans Pricing
  plan_count: 0
  slug: pelico-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Pelico Rate Limits
  slug: pelico-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pelico/pelico-2026-09-02T150946.png
security:
- kind: domain-security
  name: Pelico Domain Security
  slug: pelico-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pelico Trust Center
  slug: pelico-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, GDPR
slug: pelico
tags:
- Company
- Manufacturing
- Supply Chain
- Orchestration
- Artificial Intelligence
- ERP Integration
- Manufacturing Execution
website: https://www.pelico.ai/
---
