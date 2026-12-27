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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-facing trade-in API behind Valyuu's embedded recommerce platform. Version 1 exposes device catalog lookups (categories, brands, series, models, and model condition/attribute questions), FAQ co
  name: Valyuu Partner API
  slug: valyuu-partner-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/valyuu/security/valyuu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valyuu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://valyuu.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Valyuu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://15q6umhquujjvdoy.public.blob.vercel-storage.com/privacy-policy/(EN)%20Privacy%20policy-SCHnPlBo0ZIC7CyGhWHgpLjRIeEVLE.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://15q6umhquujjvdoy.public.blob.vercel-storage.com/selling-t%26c/(EN)%20Selling%20Terms%20and%20Conditions_Valyuu%20-LdMQiilaDa887YNj0BWw2XEGmYgLmK.pdf
- group: agent
  href: https://artifacts.apis.io/valyuu/well-known/valyuu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/valyuu-well-known.yml
- group: agent
  href: https://artifacts.apis.io/valyuu/mcp/valyuu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/valyuu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/valyuu/llms/valyuu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/valyuu-llms.txt
- group: auth
  href: https://artifacts.apis.io/valyuu/authentication/valyuu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/valyuu-authentication.yml
- group: design
  href: https://artifacts.apis.io/valyuu/lifecycle/valyuu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/valyuu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/valyuu/data-model/valyuu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/valyuu-data-model.yml
- group: start
  href: https://artifacts.apis.io/valyuu/sandbox/valyuu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/valyuu-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/valyuu/terms/valyuu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/valyuu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/valyuu/privacy/valyuu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/valyuu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/valyuu/eligibility/valyuu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/valyuu-eligibility.yml
created: '2026-07-17'
description: Valyuu is an Amsterdam-founded embedded recommerce service provider offering a plug-and-play trade-in platform that businesses integrate to buy back, resell, and recycle used consumer electronics such as smartphones, tablets, and smartwatches across Dutch, German, and English-language markets. Its partner-facing Trade-In API powers embedded trade-in flows covering device catalogs, condition questions, offers, payments, and shipping. Valyuu is a Techstars portfolio company; as of mid-2026 valyuu.com redirects to prioont.com, whose storefront is currently unreachable.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valyuu.png
layout: provider
modified: '2026-07-21'
name: Valyuu
nav: Providers
network: true
overview: 'Valyuu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recommerce, Trade-In, Circular Economy, and Consumer Electronics.


  Valyuu''s developer surface includes authentication, sandbox, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.22
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/valyuu/valyuu-2026-10-11T131554.png
security:
- kind: authentication
  name: Valyuu Authentication
  slug: valyuu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Valyuu Domain Security
  slug: valyuu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: valyuu
tags:
- Company
- Recommerce
- Trade-In
- Circular Economy
- Consumer Electronics
- Sustainability
- E-Commerce
website: https://valyuu.com/
---
