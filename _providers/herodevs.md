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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    operation_distinctiveness: distinct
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
  score: 20.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://apps.herodevs.com
  baseurl_source: declared
  description: HeroDevs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: HeroDevs API
  slug: herodevs-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/herodevs/capabilities/herodevs-capability-edges.yml
  title: HeroDevs Business Capability Map
  type: CapabilityMap
  url: capabilities/herodevs-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/herodevs/rules/herodevs-rules.yml
  title: ''
  type: Spectral
  url: rules/herodevs-rules.yml
- group: design
  href: https://artifacts.apis.io/herodevs/vocabulary/herodevs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/herodevs-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/herodevs/changelog/herodevs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/herodevs-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.herodevs.com/
- group: design
  href: https://artifacts.apis.io/herodevs/conformance/herodevs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/herodevs-conformance.yml
- group: agent
  href: https://artifacts.apis.io/herodevs/llms/herodevs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/herodevs-llms.txt
- group: agent
  href: https://artifacts.apis.io/herodevs/well-known/herodevs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/herodevs-well-known.yml
- group: other
  href: https://artifacts.apis.io/herodevs/hosts/herodevs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/herodevs-hosts.yml
- group: other
  href: https://artifacts.apis.io/herodevs/vendors/herodevs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/herodevs-vendors.yml
- group: build
  href: https://artifacts.apis.io/herodevs/packages/herodevs-packages.yml
  title: ''
  type: SDKs
  url: packages/herodevs-packages.yml
- group: build
  href: https://artifacts.apis.io/herodevs/packages/herodevs-packages.yml
  title: ''
  type: Packages
  url: packages/herodevs-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.herodevs.com/legal/terms-of-service-history
- group: operate
  title: ''
  type: Support
  url: https://support.herodevs.com/hc/en-us
- group: auth
  title: ''
  type: Security
  url: https://www.herodevs.com/blog-categories/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.herodevs.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.herodevs.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/herodevs
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.herodevs.com/h2/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.herodevs.com/blog
- group: auth
  href: https://artifacts.apis.io/herodevs/security/herodevs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/herodevs-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/herodevs/security/herodevs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herodevs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.herodevs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.herodevs.com/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://support.herodevs.com/mcp
  - status: 200
    url: https://www.herodevs.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HeroDevs provides never‑ending support (NES) for open‑source frameworks and libraries that have reached end‑of‑life. By offering security updates, vulnerability patches, and compliance documentation, HeroDevs helps enterprises keep legacy software safe without costly rewrites. Their platform covers Java, .NET, Python, JavaScript, and database technologies, delivering automated updates and audit‑ready evidence to meet regulatory requirements.
image: https://cdn.prod.website-files.com/62865614b39c464b76d339aa/62e44a1526e89cbeaa78f2df_Open%20Graph%20Image.png
layout: provider
modified: '2026-12-03'
name: HeroDevs
nav: Providers
network: true
overview: 'HeroDevs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Open Source, Legacy Support, Enterprise, and Compliance.


  The HeroDevs catalog on APIs.io includes 1 Spectral governance ruleset.


  HeroDevs'' developer surface includes changelog, support, pricing, engineering blog, documentation, and 19 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: HeroDevs API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: herodevs-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herodevs/herodevs-2026-12-08T214443.png
security:
- kind: domain-security
  name: HeroDevs Domain Security
  slug: herodevs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HeroDevs Trust Center
  slug: herodevs-trust-center
  summary_line: SOC 2
slug: herodevs
tags:
- Security
- Open Source
- Legacy Support
- Enterprise
- Compliance
website: https://www.herodevs.com/
---
