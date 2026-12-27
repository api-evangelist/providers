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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://stackav.com/
- group: company
  title: ''
  type: About
  url: https://stackav.com/about
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stackav-oss
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackav.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackav.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://stackav.com/join
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stackav/
- group: build
  href: https://artifacts.apis.io/stack-av/packages/stack-av-packages.yml
  title: ''
  type: Packages
  url: packages/stack-av-packages.yml
- group: agent
  href: https://artifacts.apis.io/stack-av/llms/stack-av-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stack-av-llms.txt
- group: auth
  href: https://artifacts.apis.io/stack-av/security/stack-av-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stack-av-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/stack-av/terms/stack-av-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stack-av-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stack-av/privacy/stack-av-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stack-av-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stack-av/eligibility/stack-av-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stack-av-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/stack-av/data-license/stack-av-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stack-av-data-license.yml
coverage:
  checked: '2026-08-29'
  detail: Stack AV sells an autonomous freight service, not software — its stackav.com Next.js site is six marketing pages (home, about, safety, join, terms, privacy) with no developer section, and while the company does run a real open-source org at github.com/stackav-oss shipping ML libraries (dltype, conch-triton-kernels), none of them is an API client and no API host exists to call.
  evidence:
  - status: 404
    url: https://stackav.com/developers
  - status: 404
    url: https://stackav.com/openapi.json
  - status: 404
    url: https://stackav.com/.well-known/api-catalog
  - status: 0
    url: https://api.stackav.com/
  - status: 200
    url: https://github.com/stackav-oss
  reason: no-developer-program
  state: none
created: '2026-08-29'
description: Stack AV is a Pittsburgh, Pennsylvania autonomous-vehicle company founded in 2023 by Bryan Salesky (CEO), Peter Rander (President) and Brett Browning (CTO) — the leadership team behind Argo AI — and backed by SoftBank Group. The company develops AI-driven autonomy software and hardware for Class 8 commercial freight trucking, targeting driver shortages, vehicle uptime, safety, operating cost and emissions, and in May 2026 unveiled its first autonomous truck built in collaboration with PACCAR and Peterbilt Motors. Stack AV runs a public open-source engineering organization at github.com/stackav-oss (dltype, conch Triton kernels, clockwork, scene-tokens, push-guard, ai-workloads). It publishes no public developer program, API reference, or machine-readable API contract as of August 2026 — the product is an autonomous freight service, not a developer platform.
image: https://stackav.com/Stack_Primary_Stacked_Blue_RGB_.jpg
layout: provider
modified: '2026-08-29'
name: Stack AV
nav: Providers
network: true
overview: Stack AV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Transportation, Trucking, and Freight.
random_paper: 34
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stack-av/stack-av-2026-09-02T160658.png
security:
- kind: domain-security
  name: Stack AV Domain Security
  slug: stack-av-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: stack-av
tags:
- Company
- Autonomous Vehicles
- Transportation
- Trucking
- Freight
- Logistics
- Artificial Intelligence
- Robotics
- Machine Learning
- Open Source
website: https://stackav.com/
---
