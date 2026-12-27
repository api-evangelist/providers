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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Fairly provides a vacation‑rental management platform.
  name: Fairly API
  slug: fairly-api-2
- description: Fairly API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Fairly API
  slug: fairly-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/fairly/rules/fairly-rules.yml
  title: ''
  type: Spectral
  url: rules/fairly-rules.yml
- group: design
  href: https://artifacts.apis.io/fairly/json-ld/fairly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fairly-context.jsonld
- group: design
  href: https://artifacts.apis.io/fairly/vocabulary/fairly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fairly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fairly/data-model/fairly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fairly-data-model.yml
- group: auth
  href: https://artifacts.apis.io/fairly/authentication/fairly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fairly-authentication.yml
- group: design
  href: https://artifacts.apis.io/fairly/conformance/fairly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fairly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fairly/llms/fairly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairly-llms.txt
- group: auth
  href: https://artifacts.apis.io/fairly/well-known/fairly-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fairly-support-security.txt
- group: agent
  href: https://artifacts.apis.io/fairly/well-known/fairly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairly-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairly/hosts/fairly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairly-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairly/vendors/fairly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairly-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.fairly.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/github-cli/github-cli/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.fairly.com/
- group: auth
  href: https://artifacts.apis.io/fairly/security/fairly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fairly.com
- group: company
  title: ''
  type: Blog
  url: https://www.fairly.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fairly.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fairly.com/general-terms-of-service
- group: company
  title: ''
  type: Press
  url: https://www.fairly.com/press
coverage:
  checked: '2026-12-01'
  detail: The Fairly website provides marketing pages but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.fairly.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fairly is a vacation‑rental management platform that empowers homeowners to list, rent, and care for their properties. Founded by former Vacasa CEO Eric Breon alongside Jeff Flitton and Subechya Person, Fairly is 100% employee‑owned and provides hyper‑local caretaker services across the United States. The company offers a full‑stack solution for owners, guests, and local partners, handling listing, booking, housekeeping, and on‑site support.
image: https://assets.production.fairly.com/marketing/home/fairly-open.png
json_schemas:
- name: PostApplicationsClientidTokenRequest
  property_count: 1
  slug: fairly-post-applications-clientid-token-request
jsonld:
- class_count: 1
  name: Fairly Context
  property_count: 1
  slug: fairly-context
layout: provider
modified: '2026-12-01'
name: Fairly
nav: Providers
network: true
overview: 'Fairly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Vacation Rentals, Property Management, Homeowners, Guest Services, and Employee-Owned.


  The Fairly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fairly''s developer surface includes authentication, support, getting-started guide, documentation, engineering blog, and 15 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Fairly API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: fairly-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 30.2
    discoverability: 76.8
    operational_transparency: 9.5
  previous_composite: 27.6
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fairly Authentication
  slug: fairly-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fairly Domain Security
  slug: fairly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fairly
tags:
- Vacation Rentals
- Property Management
- Homeowners
- Guest Services
- Employee-Owned
website: https://www.fairly.com
---
