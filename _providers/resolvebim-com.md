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
- group: design
  href: https://artifacts.apis.io/resolvebim-com/conformance/resolvebim-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resolvebim-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resolvebim-com/llms/resolvebim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resolvebim-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/resolvebim-com/well-known/resolvebim-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/resolvebim-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/resolvebim-com/well-known/resolvebim-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resolvebim-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/resolvebim-com/hosts/resolvebim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resolvebim-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/resolvebim-com/vendors/resolvebim-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resolvebim-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.resolvebim.com/legal/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.resolvebim.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.resolvebim.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.resolvebim.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.resolvebim.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.resolvebim.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.resolvebim.com/blog/navisworks-vr-headset-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.resolvebim.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ResolveBIM
- group: auth
  href: https://artifacts.apis.io/resolvebim-com/security/resolvebim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resolvebim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.resolvebim.com
- group: commercial
  href: https://artifacts.apis.io/resolvebim-com/terms/resolvebim-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/resolvebim-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/resolvebim-com/privacy/resolvebim-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/resolvebim-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/resolvebim-com/eligibility/resolvebim-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/resolvebim-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/resolvebim-com/data-license/resolvebim-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/resolvebim-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://app.resolvebim.com/mcp
  - status: 200
    url: https://www.resolvebim.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Resolve provides construction teams with high‑performance Building Information Modeling (BIM) tools that run on iPad, web browsers, and immersive VR. Its products—Resolve Field and Resolve VR—enable field crews, superintendents, owners, and reviewers to access large, federated models, verify measurements, and conduct issue tracking without specialized training. The platform integrates with Autodesk Construction Cloud, Procore, and Revizto to keep models and issues synchronized across workflows.
image: https://cdn.prod.website-files.com/6944b77e6e6e77b07879dee5/69c585906986f2efc39fd8d0_c9c0667c81c64d06e54074cf4197ca63_Resolve%20Trial%20-%20OG.png
layout: provider
modified: '2026-10-24'
name: Resolve
nav: Providers
network: true
overview: 'Resolve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include BIM, VR Collaboration, Integration, Procore, and Autodesk.


  Resolve''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 22.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.94
  coverage:
    artifact_dirs: 17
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
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resolvebim-com/resolvebim-com-2026-11-03T142213.png
security:
- kind: domain-security
  name: Resolve Domain Security
  slug: resolvebim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: resolvebim-com
tags:
- BIM
- VR Collaboration
- Integration
- Procore
- Autodesk
website: https://www.resolvebim.com
---
