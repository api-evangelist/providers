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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/manicule/security/manicule-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/manicule-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://manicule.dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://manicule.dev/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://manicule.dev/terms-of-service
- group: other
  title: ''
  type: X
  url: https://x.com/manicule
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/manicule
- group: other
  href: https://artifacts.apis.io/manicule/privacy/manicule-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/manicule-privacy-policy.yml
created: '2026-07-17'
description: Manicule is an AI-native technical documentation studio, backed by Y Combinator (Spring 2026), that specializes in developer relations and technical content for developer-tool and AI-native companies. It builds documentation from scratch, revamps existing docs, and provides ongoing maintenance as products evolve, pairing AI agents for auditing, code verification, and scaling with human expertise in information architecture, writing, and creative direction. Its work spans documentation, blogs, cookbooks, videos, and SEO, optimized for discovery by both AI agents and human developers. Clients include Supermemory, Greptile, Reducto, Rootly, Promptlayer, and Skyvern. Manicule is a professional-services company, not an API provider — it publishes no public API, SDK, or MCP surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/manicule.png
layout: provider
modified: '2026-07-20'
name: Manicule
nav: Providers
network: true
overview: Manicule is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Relations, Technical Documentation, AI-Native Content, and Developer Tools.
random_paper: 6
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.14
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/manicule/manicule-2026-07-25T230045.png
security:
- kind: domain-security
  name: Manicule Domain Security
  slug: manicule-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: manicule
tags:
- Company
- Developer Relations
- Technical Documentation
- AI-Native Content
- Developer Tools
- Content Studio
- Y Combinator
website: https://manicule.dev
---
