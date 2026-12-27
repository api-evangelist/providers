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
- group: auth
  href: https://artifacts.apis.io/booknook/security/booknook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/booknook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.booknook.com/
- group: company
  title: ''
  type: About
  url: https://www.booknook.com/about
- group: operate
  title: ''
  type: Support
  url: https://support.booknook.com/s/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.booknook.com/knowledge-base/
- group: company
  title: ''
  type: Blog
  url: https://blog.booknook.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.booknook.com/rss.xml
- group: operate
  title: ''
  type: StatusPage
  url: https://booknook.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.booknook.com/product-updates/
- group: start
  title: ''
  type: Login
  url: https://app.booknooklearning.com/student/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.booknook.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.booknook.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BookNook
- group: operate
  title: ''
  type: Contact
  url: https://www.booknook.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.booknook.com/careers
- group: design
  href: https://artifacts.apis.io/booknook/lifecycle/booknook-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/booknook-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/booknook/changelog/booknook-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/booknook-changelog.yml
- group: design
  href: https://artifacts.apis.io/booknook/conformance/booknook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/booknook-conformance.yml
- group: auth
  href: https://artifacts.apis.io/booknook/conformance/booknook-conformance.yml
  title: ''
  type: Compliance
  url: conformance/booknook-conformance.yml
- group: agent
  href: https://artifacts.apis.io/booknook/llms/booknook-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/booknook-llms.txt
- group: commercial
  href: https://artifacts.apis.io/booknook/terms/booknook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/booknook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/booknook/privacy/booknook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/booknook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/booknook/eligibility/booknook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/booknook-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/booknook/ai-preferences/booknook-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/booknook-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/booknook/data-license/booknook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/booknook-data-license.yml
coverage:
  checked: '2026-08-08'
  detail: 'BookNook runs a production API service — api.booknooklearning.com answers 200 with {"success":true,"message":"BookNook API: ..."} and "API" is a named component on its public Statuspage — but it is the tutoring platform''s own backend, not a product: no developer portal, no reference, no OpenAPI/GraphQL/MCP/agent card at any probed path on that host or on www.booknook.com, no SDK on any registry, and the GitHub org''s single public repo is a fork of node-db-migrate; districts integrate through Clever Secure Sync and ClassLink SSO, where BookNook is the consumer of someone else''s API.'
  evidence:
  - status: 200
    url: https://api.booknooklearning.com/
  - status: 404
    url: https://api.booknooklearning.com/openapi.json
  - status: 404
    url: https://api.booknooklearning.com/graphql
  - status: 404
    url: https://www.booknook.com/llms.txt
  - status: 404
    url: https://www.booknook.com/.well-known/agent-card.json
  - status: 200
    url: https://booknook.statuspage.io/api/v2/components.json
  reason: no-developer-program
  state: none
created: '2026-08-08'
description: BookNook is a K-8 high-impact tutoring company that delivers live 1:1 and small-group virtual instruction in reading and math through its own online learning platform. Schools and districts license the platform and either use BookNook's trained tutor corps or run sessions with their own staff; educators work from a district dashboard that reports attendance, session detail, lesson-band progress, and math engagement and understanding scores. Students and staff reach the platform at app.booknooklearning.com and sign in manually or through Clever Instant Login and ClassLink single sign-on, with district rosters provisioned by Clever Secure Sync. BookNook operates a production API service (api.booknooklearning.com, listed as an "API" component on its public status page), but it is the platform's own backend — BookNook publishes no developer portal, no API reference, and no machine-readable contract, and its integration surface is consumed from partner platforms (Clever, ClassLink,
  Ed-Fi) rather than published as its own.
image: https://www.booknook.com/hubfs/booknook-512-icon.png
layout: provider
modified: '2026-08-08'
name: BookNook
nav: Providers
network: true
overview: 'BookNook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Tutoring, and K-12.


  BookNook''s developer surface includes support, engineering blog, changelog, and 22 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 18.4
      score: 20.0
      weight: 0.15
    base: 23.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.47
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 23.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: coppa
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/booknook/booknook-2026-09-02T144934.png
security:
- kind: domain-security
  name: BookNook Domain Security
  slug: booknook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: booknook
tags:
- Company
- Education
- EdTech
- Tutoring
- K-12
- Learning Platform
- Reading
- Mathematics
- Student Data
- Rostering
website: https://www.booknook.com/
---
