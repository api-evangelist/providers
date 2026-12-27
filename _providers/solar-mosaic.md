---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    mcp_server: verified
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Mosaic Financing API is the integration surface Solar Mosaic published for its solar installer, dealer and capital partners, documented on a ReadMe-hosted developer portal titled "Mosaic Financing
  name: Mosaic Financing API
  slug: solar-mosaic-financing-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/solar-mosaic/security/solar-mosaic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solar-mosaic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinmosaic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.joinmosaic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solarmosaic
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solarservicingllc.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solarservicingllc.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://solarservicingllc.com/contact-us/
- group: design
  href: https://artifacts.apis.io/solar-mosaic/lifecycle/solar-mosaic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solar-mosaic-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/solar-mosaic/packages/solar-mosaic-packages.yml
  title: ''
  type: Packages
  url: packages/solar-mosaic-packages.yml
- group: commercial
  href: https://artifacts.apis.io/solar-mosaic/plans/solar-mosaic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solar-mosaic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/solar-mosaic/rate-limits/solar-mosaic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solar-mosaic-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/solar-mosaic/llms/solar-mosaic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solar-mosaic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/solar-mosaic/terms/solar-mosaic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solar-mosaic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solar-mosaic/privacy/solar-mosaic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solar-mosaic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solar-mosaic/eligibility/solar-mosaic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solar-mosaic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/solar-mosaic/ai-preferences/solar-mosaic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/solar-mosaic-ai-preferences.yml
coverage:
  checked: '2026-08-28'
  detail: Solar Mosaic filed Chapter 11 on 2025-06-09 and its portfolio was acquired by Solar Servicing LLC, which does not originate new loans — joinmosaic.com now 301-redirects to solarservicingllc.com, the api.joinmosaic.com host answers nginx 503 on every path, and the Mosaic status page returns 200 with the title "Mosaic Status - Page Inactive"; the only surviving API surface is a ReadMe portal titled "Mosaic Financing API" whose every path 302s to a password gate.
  evidence:
  - status: 200
    url: https://joinmosaic.com/
  - status: 503
    url: https://api.joinmosaic.com/
  - status: 302
    url: https://developer.joinmosaic.com/
  - status: 200
    url: https://status.joinmosaic.com
  reason: defunct
  state: none
created: '2026-08-28'
description: Solar Mosaic, Inc. (trading as Mosaic) was a residential clean-energy lender founded in Oakland, California in 2010, originally as a solar crowdfunding platform and from 2014 as a point-of-sale financing platform for residential solar, battery storage and other sustainable home improvements funded through third-party capital partners. Mosaic originated loans through a dealer/installer channel and backed more than $15 billion in home energy loans across roughly 360,000 households. Its integration surface for installer and capital partners was the Mosaic Financing API, documented on a password-protected ReadMe developer portal at developer.joinmosaic.com. Solar Mosaic filed for Chapter 11 bankruptcy in the Southern District of Texas on 2025-06-09 and its loan portfolio was acquired in September 2025 by Solar Servicing LLC, which stated it would not originate new solar loans. As of this profile the joinmosaic.com website 301-redirects to solarservicingllc.com, the api.joinmosaic.com
  host returns HTTP 503, and the Mosaic status page reports "Page Inactive".
image: https://files.readme.io/0b31c0e-small-imageedit_17_2765500207.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.joinmosaic.com over HTTP.
  name: Solar Mosaic MCP Server
  slug: solar-mosaic
modified: '2026-09-15'
name: Solar Mosaic
nav: Providers
network: true
overview: 'Solar Mosaic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Solar, and Clean Energy.


  Solar Mosaic''s developer surface includes support and 15 more developer resources.'
plans:
- name: Solar Mosaic Plans Pricing
  plan_count: 0
  slug: solar-mosaic-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Solar Mosaic Rate Limits
  slug: solar-mosaic-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/solar-mosaic/solar-mosaic-2026-09-02T160117.png
security:
- kind: domain-security
  name: Solar Mosaic Domain Security
  slug: solar-mosaic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solar-mosaic
tags:
- Company
- Financial Services
- Lending
- Solar
- Clean Energy
- Home Improvement Finance
- Point of Sale Financing
- Consumer Finance
- Defunct
website: https://joinmosaic.com/
---
