---
access_model:
  confidence: medium
  label: Customer-only
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://docs.rainbowstandard.io/other/terms-and-contracts/rainbow-standard-and-registry-fees
  - https://rainbowstandard.io/get-started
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
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/riverse/rate-limits/riverse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riverse-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/riverse/security/riverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riverse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rainbowstandard.io/
- group: docs
  title: Rainbow Standard Documentation
  type: Documentation
  url: https://docs.rainbowstandard.io/
- group: start
  title: Rainbow Registry — public credit registry
  type: Registry
  url: https://registry.rainbowstandard.io/
- group: start
  title: Get started as a project developer
  type: GettingStarted
  url: https://rainbowstandard.io/get-started
- group: operate
  title: General inquiries
  type: Support
  url: https://rainbowstandard.io/general-inquiries
- group: company
  title: Rainbow Updates
  type: Blog
  url: https://rainbowstandard.io/updates
- group: commercial
  title: Rainbow Standard and Registry Fees
  type: Pricing
  url: https://docs.rainbowstandard.io/other/terms-and-contracts/rainbow-standard-and-registry-fees
- group: commercial
  href: https://artifacts.apis.io/riverse/plans/riverse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riverse-plans-pricing.yml
- group: commercial
  title: User Terms & Guidelines
  type: TermsOfService
  url: https://docs.rainbowstandard.io/other/terms-and-contracts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.rainbowstandard.io/other/terms-and-contracts/privacy-policy
- group: agent
  href: https://artifacts.apis.io/riverse/llms/riverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riverse-llms.txt
- group: other
  title: Content Signals declaration in docs robots.txt
  type: ContentSignal
  url: https://docs.rainbowstandard.io/robots.txt
- group: design
  href: https://artifacts.apis.io/riverse/vocabulary/riverse-vocabulary.yml
  title: Rainbow Standard Glossary
  type: Vocabulary
  url: vocabulary/riverse-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/riverse/changelog/riverse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/riverse-changelog.yml
- group: operate
  title: Rainbow Standard Rules version history
  type: ChangeLog
  url: https://docs.rainbowstandard.io/rainbow-standard-documents/rainbow-standard-rules/version-history
- group: design
  href: https://artifacts.apis.io/riverse/lifecycle/riverse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/riverse-lifecycle.yml
- group: operate
  title: Standard and methodology revision, discontinuation and archival policy
  type: Deprecation
  url: https://docs.rainbowstandard.io/rainbow-standard-documents/procedures-manual/standard-and-methodologies
- group: design
  href: https://artifacts.apis.io/riverse/conformance/riverse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riverse-conformance.yml
- group: auth
  title: Governance & Integrity — KYC, AML, anti-bribery, COI, complaints and CSR policies
  type: Compliance
  url: https://docs.rainbowstandard.io/other/governance-and-integrity
- group: auth
  href: https://artifacts.apis.io/riverse/security/riverse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riverse-vulnerability-disclosure.yml
- group: auth
  title: Registry incident and vulnerability reporting procedure
  type: Security
  url: https://docs.rainbowstandard.io/rainbow-standard-documents/procedures-manual/registry-requirements
- group: auth
  href: https://artifacts.apis.io/riverse/security/riverse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/riverse-trust-center.yml
- group: auth
  title: Administrative Oversight Record — published twice-yearly Registry IT audits
  type: Compliance
  url: https://docs.rainbowstandard.io/other/administrative-oversight
- group: operate
  href: https://artifacts.apis.io/riverse/deprecation/riverse-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/riverse-deprecation-policy.yml
coverage:
  checked: '2026-08-17'
  detail: Rainbow's own published fee schedule confirms an API exists — "Rainbow does not charge additional costs for retirement, transfers or API connections" — but the connection is only available to Arc/Registry account holders and not one of the 163 public documentation pages describes an endpoint, base URL, auth model or spec.
  evidence:
  - status: 200
    url: https://docs.rainbowstandard.io/other/terms-and-contracts/rainbow-standard-and-registry-fees.md
  - status: 200
    url: https://docs.rainbowstandard.io/llms.txt
  - status: 404
    url: https://arc.rainbowstandard.io/api/openapi.json
  - status: 404
    url: https://registry.rainbowstandard.io/openapi.json
  - status: 0
    url: https://api.rainbowstandard.io/
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'Rainbow — formerly Riverse, whose riverse.io domain now 301s to rainbowstandard.io — is a carbon crediting programme and registry that certifies and issues Rainbow Carbon Credits (RCCs) from engineered carbon removal and greenhouse-gas reduction projects across biochar, BiCRS/BioCCS, enhanced rock weathering, ex-situ mineralization, biogas from anaerobic digestion, biobased construction materials, battery second life and electronics refurbishment. The programme is ICVCM Core-Carbon-Principles approved, ICROA endorsed, approved as a Frontier credit issuer, and runs EU CRCF-compliant plus CORSIA and Paris Agreement Article 6 crediting tracks. It operates two platforms: Arc (arc.rainbowstandard.io), the project-developer certification and MRV platform launched October 2025, and the public Rainbow Registry (registry.rainbowstandard.io) where every project, credit block, serial number and retirement is published. Its public surface is a 163-page GitBook documentation hub of standard
  rules, procedures, methodologies, fees and governance policies, served with a real llms.txt and a Content-Signal AI-usage declaration. No OpenAPI, AsyncAPI, GraphQL SDL, SDK, MCP server or A2A agent card is served on any Rainbow host; the only public acknowledgement that an API exists at all is a single line in the published fee schedule confirming that API connections carry no additional cost.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riverse.png
layout: provider
modified: '2026-08-17'
name: Rainbow
nav: Providers
network: true
overview: 'Rainbow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon Credits, Carbon Removal, Carbon Markets, and Sustainability.


  Rainbow''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, changelog, and 20 more developer resources.'
plans:
- name: Rainbow Plans Pricing
  plan_count: 4
  slug: riverse-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Rainbow Rate Limits
  slug: riverse-rate-limits
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 31.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.73
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.3
    catalog_earned_first_party: 12.0
    catalog_gap: 74.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 35.7
  previous_composite: 33.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/riverse/riverse-2026-09-02T153933.png
security:
- kind: domain-security
  name: Rainbow Domain Security
  slug: riverse-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rainbow Vulnerability Disclosure
  slug: riverse-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rainbow Trust Center
  slug: riverse-trust-center
  summary_line: note, programme, information_security
slug: riverse
tags:
- Company
- Carbon Credits
- Carbon Removal
- Carbon Markets
- Sustainability
- Climate
- Registry
- Certification
- MRV
- Verification
- Biochar
website: https://rainbowstandard.io/
---
