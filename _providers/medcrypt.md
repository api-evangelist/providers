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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Medcrypt Agentic Access
  operation_count: 7
  slug: medcrypt-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://www.medcrypt.com
  baseurl_source: declared
  description: Discovery and crawler files
  name: Medcrypt Discovery API
  slug: medcrypt-discovery-api
- baseURL: https://www.medcrypt.com
  baseurl_source: declared
  description: The Medcrypt Website API API from Medcrypt, for medcrypt website api.
  name: Medcrypt Medcrypt Website API
  slug: medcrypt-medcrypt-website-api-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/medcrypt/agentic-access/medcrypt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medcrypt-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/medcrypt/plans/medcrypt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medcrypt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/medcrypt/rules/medcrypt-rules.yml
  title: ''
  type: Spectral
  url: rules/medcrypt-rules.yml
- group: design
  href: https://artifacts.apis.io/medcrypt/json-ld/medcrypt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/medcrypt-context.jsonld
- group: design
  href: https://artifacts.apis.io/medcrypt/vocabulary/medcrypt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/medcrypt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/medcrypt/data-model/medcrypt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/medcrypt-data-model.yml
- group: operate
  href: https://artifacts.apis.io/medcrypt/changelog/medcrypt-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/medcrypt-changelog.yml
- group: design
  href: https://artifacts.apis.io/medcrypt/errors/medcrypt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/medcrypt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/medcrypt/conformance/medcrypt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/medcrypt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/medcrypt/llms/medcrypt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medcrypt-llms.txt
- group: agent
  href: https://artifacts.apis.io/medcrypt/well-known/medcrypt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medcrypt-well-known.yml
- group: other
  href: https://artifacts.apis.io/medcrypt/hosts/medcrypt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medcrypt-hosts.yml
- group: other
  href: https://artifacts.apis.io/medcrypt/vendors/medcrypt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medcrypt-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.medcrypt.com/trust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.medcrypt.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.medcrypt.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.medcrypt.com/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.medcrypt.com/msi/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.medcrypt.com/helm/get-started-with-helm/quickstart-process
- group: docs
  title: ''
  type: Documentation
  url: https://docs.medcrypt.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.medcrypt.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MedCrypt
- group: auth
  href: https://artifacts.apis.io/medcrypt/security/medcrypt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medcrypt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medcrypt.com
created: '2026-12-15'
description: Medcrypt provides a security intelligence platform for medical device manufacturers to achieve FDA cybersecurity compliance. Their services include threat modeling, SBOM and vulnerability management, regulatory intelligence, and expert advisory retainer. Medcrypt helps companies prepare and submit FDA premarket cybersecurity documentation, offering a platform that automates evidence generation and ensures ongoing post‑market monitoring.
image: https://www.medcrypt.com/og-image.png
json_schemas:
- name: ApiIndex
  property_count: 5
  slug: medcrypt-api-index
- name: Linkset
  property_count: 1
  slug: medcrypt-linkset
jsonld:
- class_count: 3
  name: Medcrypt Context
  property_count: 14
  slug: medcrypt-context
layout: provider
modified: '2026-12-15'
name: Medcrypt
nav: Providers
network: true
overview: 'Medcrypt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Discovery API and Medcrypt Website API. Tagged areas include Medical Devices, Cybersecurity, FDA Compliance, Platform, and Threat Modeling.


  The Medcrypt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Medcrypt''s developer surface includes changelog, pricing, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: Medcrypt Plans Pricing
  plan_count: 3
  slug: medcrypt-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Medcrypt API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: medcrypt-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 45.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.27
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 27.9
    discoverability: 85.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Medcrypt Domain Security
  slug: medcrypt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medcrypt
tags:
- Medical Devices
- Cybersecurity
- FDA Compliance
- Platform
- Threat Modeling
website: https://www.medcrypt.com
---
