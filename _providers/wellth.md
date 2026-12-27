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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The production GraphQL API behind the Wellth member mobile app and the Wellth internal dashboard. Confirmed live at https://api.wellthapp.com/graphql: the endpoint is an Apollo Server deployment (stac'
  name: Wellth GraphQL API
  slug: graphql
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/wellth/security/wellth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wellthapp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wellthapp.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.wellthapp.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wellth-app
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wellthapp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wellthapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wellthapp.com/privacy-policy
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/wellth_stock/
- group: build
  href: https://artifacts.apis.io/wellth/packages/wellth-packages.yml
  title: ''
  type: Packages
  url: packages/wellth-packages.yml
- group: design
  href: https://artifacts.apis.io/wellth/conformance/wellth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wellth-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.wellthapp.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/wellth/lifecycle/wellth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wellth-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wellth/conventions/wellth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wellth-conventions.yml
- group: design
  href: https://artifacts.apis.io/wellth/errors/wellth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wellth-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/wellth/llms/wellth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellth-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wellth/terms/wellth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wellth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wellth/privacy/wellth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wellth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wellth/compliance/wellth-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wellth-compliance.yml
- group: other
  href: https://artifacts.apis.io/wellth/eligibility/wellth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wellth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wellth/data-license/wellth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wellth-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: Wellth runs a real production GraphQL API at api.wellthapp.com/graphql — its own status page lists a "Wellth API" component — but Apollo Server introspection is disabled in production (INTROSPECTION_DISABLED), there is no developer portal or reference documentation anywhere on wellthapp.com, and every other path on the API host answers 200 with the plain-text stub "Please use the /graphql route for access to useful data", so no schema, operation list or auth model can be read by any anonymous machine.
  evidence:
  - status: 200
    url: https://api.wellthapp.com/graphql
  - status: 404
    url: https://www.wellthapp.com/openapi.json
  - status: 404
    url: https://www.wellthapp.com/llms.txt
  - status: 200
    url: https://status.wellthapp.com/api/v2/summary.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-05'
description: Wellth is a digital health company that applies behavioral economics to care-plan adherence for health plans and providers. Members use the Wellth mobile app to complete daily check-ins — photographing medications, logging blood pressure or glucose readings, confirming appointments and screenings — and earn financial rewards for staying on plan. Wellth sells into Medicare Advantage and D-SNP, Medicaid, ACA marketplace, employer and provider lines of business, and reports reductions in high-cost utilization, emergency department visits and readmissions. The company operates a production GraphQL API at api.wellthapp.com/graphql (Apollo Server, internally versioned apiv4) that backs the member mobile app and its internal dashboard, and publishes an Atlassian status page whose components include "Wellth API". The API is not accompanied by a public developer portal, reference documentation or machine-readable contract, and GraphQL introspection is disabled in production.
image: https://www.wellthapp.com/images/uploads/brand/wellth-social-image.png
layout: provider
modified: '2026-08-05'
name: Wellth
nav: Providers
network: true
overview: 'Wellth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Digital Health, and Medication Adherence.


  Wellth''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 20.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.21
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 21.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wellth/wellth-2026-09-02T170611.png
security:
- kind: domain-security
  name: Wellth Domain Security
  slug: wellth-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wellth
tags:
- Company
- Health
- Healthcare
- Digital Health
- Medication Adherence
- Behavioral Health
- Health Plans
- Medicare
- Medicaid
- Patient Engagement
- Rewards
- GraphQL
- Mobile
website: https://www.wellthapp.com/
---
