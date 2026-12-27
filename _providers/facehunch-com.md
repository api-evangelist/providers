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
    agent_skills: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reverse face search service allowing users to upload a photo and retrieve public web pages where the face appears.
  name: Facehunch API
  slug: facehunch-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/facehunch-com/plans/facehunch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/facehunch-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/facehunch-com/llms/facehunch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facehunch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/facehunch-com/well-known/facehunch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/facehunch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/facehunch-com/hosts/facehunch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facehunch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/facehunch-com/vendors/facehunch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facehunch-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/facehunch-com/packages/facehunch-com-packages.yml
  title: ''
  type: SDKs
  url: packages/facehunch-com-packages.yml
- group: build
  href: https://artifacts.apis.io/facehunch-com/packages/facehunch-com-packages.yml
  title: ''
  type: Packages
  url: packages/facehunch-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://facehunch.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://facehunch.com/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facehunch.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/facehunch
- group: auth
  href: https://artifacts.apis.io/facehunch-com/security/facehunch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facehunch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://facehunch.com/
- group: company
  title: ''
  type: Blog
  url: https://facehunch.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://facehunch.com/pricing
- group: commercial
  href: https://artifacts.apis.io/facehunch-com/terms/facehunch-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/facehunch-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/facehunch-com/privacy/facehunch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/facehunch-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/facehunch-com/eligibility/facehunch-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/facehunch-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facehunch/agent-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/facehunch/plugin
coverage:
  checked: '2026-11-07'
  detail: Public documentation describes the reverse face search service but no machine‑readable API specification (OpenAPI/GraphQL/AsyncAPI) is published.
  evidence:
  - status: 200
    url: https://facehunch.com/app
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Facehunch offers a reverse face search service that lets users upload a photo and discover public web pages where that face appears. It supports use cases such as dating safety, catfish detection, scammer identification, and personal verification. Searches cost $4.99 per search with no subscription required.
image: https://facehunch.com/social.png
layout: provider
modified: '2026-11-07'
name: Facehunch
nav: Providers
network: true
overview: 'Facehunch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Face Recognition, Reverse Image Search, Privacy, Security, and Artificial Intelligence.


  Facehunch''s developer surface includes support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Facehunch Plans Pricing
  plan_count: 3
  slug: facehunch-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Facehunch Rate Limits
  slug: facehunch-com-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 17.9
      score: 13.7
      weight: 0.15
    base: 23.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Facehunch Domain Security
  slug: facehunch-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: facehunch-com
tags:
- Face Recognition
- Reverse Image Search
- Privacy
- Security
- Artificial Intelligence
website: https://facehunch.com/
---
