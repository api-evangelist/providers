---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Kukie.io Agentic Access
  operation_count: 46
  slug: kukie-io-agentic-access
  summary_line: 46 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: 'The accessibility widget a site can show beside its banner: its settings and the site''s own texts for its panel.'
  name: Kukie.io Accessibility widget API
  slug: kukie-io-accessibility-widget-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: The calling API key, its organisation and plan, and your API traffic.
  name: Kukie.io Account API
  slug: kukie-io-account-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: A site's banner settings, the banner on or off switch, and the banner texts of each language.
  name: Kukie.io Banner API
  slug: kukie-io-banner-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: A site's consent records and consent statistics.
  name: Kukie.io Consent API
  slug: kukie-io-consent-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: The cookies a site's banner lists, their categories, and moving cookies into a category.
  name: Kukie.io Cookies API
  slug: kukie-io-cookies-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: The events of your organisation, as a webhook delivery reports them, for the 30 days they are kept.
  name: Kukie.io Events API
  slug: kukie-io-events-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: The Kukie.io API API from Kukie.io, for kukie.io api.
  name: Kukie.io Kukie.io API
  slug: kukie-io-kukie-io-api-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: The Openapi.json API from Kukie.io, for openapi.json.
  name: Kukie.io Openapi.json API
  slug: kukie-io-openapi-json-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: The consent settings a site's banner uses for visitors in each region.
  name: Kukie.io Region rules API
  slug: kukie-io-region-rules-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: The scan report of a scan that ran to its end, and its JSON Schema.
  name: Kukie.io Scan reports API
  slug: kukie-io-scan-reports-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: 'Cookie scans of a site: start one, follow it, and read the cookies it found.'
  name: Kukie.io Scans API
  slug: kukie-io-scans-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: 'The websites of your organisation that run the Kukie.io banner: list, read, create, change and delete them, and check that the banner is installed.'
  name: Kukie.io Sites API
  slug: kukie-io-sites-api
- baseURL: https://api.kukie.io
  baseurl_source: declared
  description: 'Webhook endpoints: the addresses your organisation wants its events sent to, their signing secrets and a test event.'
  name: Kukie.io Webhooks API
  slug: kukie-io-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Kukie Io Webhooks
  slug: kukie-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/kukie-io/agentic-access/kukie-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kukie-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/kukie-io/rate-limits/kukie-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kukie-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kukie-io/plans/kukie-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kukie-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/rules/kukie-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kukie-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/json-ld/kukie-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kukie-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kukie-io/vocabulary/kukie-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kukie-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kukie-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/asyncapi/kukie-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kukie-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/data-model/kukie-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kukie-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/kukie-io/changelog/kukie-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kukie-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/conventions/kukie-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kukie-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/conventions/kukie-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kukie-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kukie-io/authentication/kukie-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kukie-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/lifecycle/kukie-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kukie-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/errors/kukie-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kukie-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kukie-io/conformance/kukie-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kukie-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kukie-io/llms/kukie-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kukie-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kukie-io/well-known/kukie-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kukie-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kukie-io/hosts/kukie-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kukie-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kukie-io/vendors/kukie-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kukie-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kukie.io/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://kukie.io/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kukie.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://kukie.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.kukie.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kukie-io
- group: docs
  title: ''
  type: Documentation
  url: https://kukie.io/blog/category/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://kukie.io/docs/api/changelog
- group: company
  title: ''
  type: Blog
  url: https://kukie.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://kukie.io/docs/getting-started/create-account-add-site
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.kukie.io</code
- group: docs
  title: ''
  type: APIReference
  url: https://kukie.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/kukie-io/security/kukie-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kukie-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kukie.io/
created: '2026-12-25'
description: Kukie.io provides cookie consent software for GDPR and CCPA, offering a multilingual consent banner, cookie scanner, and a record of user choices. The platform supports over 70 languages and includes free and paid plans, targeting website owners needing compliance solutions. It aims to centralize consent management in one place, simplifying regulatory adherence for businesses.
image: https://kukie.io/storage/marketing/kukie-social-share.webp
json_schemas:
- name: account
  property_count: 8
  slug: kukie-io-account
- name: banner_settings
  property_count: 51
  slug: kukie-io-banner-settings
- name: banner_text
  property_count: 19
  slug: kukie-io-banner-text
- name: consent_stats
  property_count: 12
  slug: kukie-io-consent-stats
- name: installation_check
  property_count: 14
  slug: kukie-io-installation-check
- name: region_rule
  property_count: 19
  slug: kukie-io-region-rule
jsonld:
- class_count: 24
  name: Kukie Io Context
  property_count: 198
  slug: kukie-io-context
layout: provider
modified: '2026-12-25'
name: Kukie.io
nav: Providers
network: true
overview: 'Kukie.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accessibility widget API, Account API, Banner API, and 10 more. Tagged areas include Cookie Consent, GDPR, CCPA, Consent Management, and Privacy.


  The Kukie.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kukie.io''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 27 more developer resources.'
plans:
- name: Kukie.io Plans Pricing
  plan_count: 4
  slug: kukie-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 10
  name: Kukie.io Rate Limits
  slug: kukie-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Kukie.io API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 10
  slug: kukie-io-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.18
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Kukie.io Authentication
  slug: kukie-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kukie.io Domain Security
  slug: kukie-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: kukie-io-create-site-with-check-and-copy
  slug: kukie-io-create-site-with-check-and-copy
  url: https://artifacts.apis.io/kukie-io/skills/kukie-io-create-site-with-check-and-copy.md
slug: kukie-io
tags:
- Cookie Consent
- GDPR
- CCPA
- Consent Management
- Privacy
- Cookie Scanner
- Analytics
website: https://kukie.io/
---
