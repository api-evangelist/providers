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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Bunstation API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-03); not the provider''s own document.'
  name: Bunstation API
  slug: bunstation-com-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bunstation-com/plans/bunstation-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bunstation-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bunstation-com/rules/bunstation-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bunstation-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bunstation-com/vocabulary/bunstation-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bunstation-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bunstation-com/conformance/bunstation-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bunstation-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bunstation-com/llms/bunstation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bunstation-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/bunstation-com/well-known/bunstation-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bunstation-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bunstation-com/hosts/bunstation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bunstation-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bunstation-com/vendors/bunstation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bunstation-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bunstation.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://bunstation.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kryszczan
- group: docs
  title: ''
  type: Documentation
  url: https://bunstation.com/docs
- group: company
  title: ''
  type: Blog
  url: https://bunstation.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://bunstation.com/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/bunstation-com/security/bunstation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunstation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bunstation.com/
- group: other
  href: https://artifacts.apis.io/bunstation-com/privacy/bunstation-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bunstation-com-privacy-policy.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://bunstation.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Bunstation AI Website Builder provides a modern, responsive website creation platform powered by artificial intelligence. Users can generate, customize, and launch websites in minutes without coding, with options for free starter plans and paid Pro plans that add custom domains, increased storage, and advanced features. The service emphasizes ease of use, AI-driven design suggestions, and rapid deployment for individuals and businesses seeking an online presence.
image: https://cdn.bunstation.com/projects/2130a972-d1a2-4ee0-b110-994011dee2b1/7293573f-36a6-4a61-ba4f-cc0db38873f2/og-image.png
layout: provider
modified: '2026-11-03'
name: Bunstation
nav: Providers
network: true
overview: 'Bunstation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, No-Code, Software-as-a-Service, and Marketing.


  The Bunstation catalog on APIs.io includes 1 Spectral governance ruleset.


  Bunstation''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Bunstation Plans Pricing
  plan_count: 3
  slug: bunstation-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Bunstation API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: bunstation-com-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 26.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.37
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 26.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bunstation Domain Security
  slug: bunstation-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bunstation-com
tags:
- Artificial Intelligence
- Website Builder
- No-Code
- Software-as-a-Service
- Marketing
website: https://bunstation.com/
---
