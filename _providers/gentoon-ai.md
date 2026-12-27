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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gentoon-ai/plans/gentoon-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gentoon-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gentoon-ai/conformance/gentoon-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gentoon-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gentoon-ai/llms/gentoon-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gentoon-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/gentoon-ai/well-known/gentoon-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gentoon-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gentoon-ai/hosts/gentoon-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gentoon-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gentoon-ai/vendors/gentoon-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gentoon-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gentoon.ai/en/terms
- group: operate
  title: ''
  type: Support
  url: https://www.gentoon.ai/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gentoon.ai/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gentoon.ai/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.gentoon.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gentoon.ai/help/getting-started
- group: auth
  href: https://artifacts.apis.io/gentoon-ai/security/gentoon-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gentoon-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gentoon.ai/
coverage:
  checked: '2026-11-09'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.gentoon.ai/help/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GenToon is an AI-powered webtoon creation platform that enables users to generate comic panels, storylines, and characters from textual prompts. The service supports 21 languages, offers a free tier with 150 credits, and provides tools for both creators and readers to explore AI-generated comics. It includes a studio for editing, a community showcase, and integrates with iOS and Android apps. GenToon emphasizes user privacy, stating that submitted content is not used to train AI models.
image: https://www.gentoon.ai/og-image.png
layout: provider
modified: '2026-11-09'
name: GenToon
nav: Providers
network: true
overview: 'GenToon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Webtoon, Creative, Platform, and Gen Toon.


  GenToon''s developer surface includes support, pricing, engineering blog, getting-started guide, and 10 more developer resources.'
plans:
- name: GenToon Plans Pricing
  plan_count: 8
  slug: gentoon-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 21.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gentoon-ai/gentoon-ai-2026-12-08T211738.png
security:
- kind: domain-security
  name: GenToon Domain Security
  slug: gentoon-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gentoon-ai
tags:
- Artificial Intelligence
- Webtoon
- Creative
- Platform
- Gen Toon
website: https://www.gentoon.ai/
---
