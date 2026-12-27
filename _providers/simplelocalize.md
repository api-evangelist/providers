---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: SimpleLocalize Agentic Access
  operation_count: 16
  slug: simplelocalize-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- description: The SimpleLocalize Language API provides endpoints to create, list, update, and delete languages within a project. Each language is identified by a unique key and requires API key authentication via t
  name: SimpleLocalize Language API
  slug: language-api
- description: The SimpleLocalize Projects API allows creation and listing of translation projects. It uses Personal Token authentication (Bearer) rather than API keys, enabling multi-project management workflows.
  name: SimpleLocalize Projects API
  slug: projects-api
- description: The SimpleLocalize Customer API enables creation and management of customer-specific translations. Customers represent end-user segments with their own translation overrides, identified by a unique cu
  name: SimpleLocalize Customer API
  slug: customer-api
- baseURL: https://api.simplelocalize.io
  baseurl_source: declared
  description: Manage customer-specific translation segments
  name: SimpleLocalize Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers in the project
    question: Which customers have their own translation keys in the project?
  - id: createCustomer
    intent: Create a customer record
    question: How do I add a new customer to the project?
  - id: getCustomer
    intent: Get a customer's details
    question: What details are stored for a customer?
  - id: updateCustomer
    intent: Update a customer's key or description
    question: Can I rename an existing customer?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from the project?
  phrasing_ops: 5
  slug: simplelocalize-customers-api
- baseURL: https://api.simplelocalize.io
  baseurl_source: declared
  description: Export translation files in various formats
  name: SimpleLocalize Export API
  phrasing_intents:
  - id: exportTranslations
    intent: Export translation files
    question: How do I download all translations as a file?
  phrasing_ops: 1
  slug: simplelocalize-export-api
- baseURL: https://api.simplelocalize.io
  baseurl_source: declared
  description: Import translation files in various formats
  name: SimpleLocalize Import API
  phrasing_intents:
  - id: importTranslations
    intent: Import translation files
    question: How do I upload a JSON or YAML file of translations into SimpleLocalize?
  phrasing_ops: 1
  slug: simplelocalize-import-api
- baseURL: https://api.simplelocalize.io
  baseurl_source: declared
  description: Manage project languages
  name: SimpleLocalize Languages API
  phrasing_intents:
  - id: listLanguages
    intent: List languages in the project
    question: Which languages are configured in my SimpleLocalize project?
  - id: createLanguage
    intent: Add a new language to the project
    question: How do I add a new language, like French, to my project?
  - id: updateLanguage
    intent: Rename or change a language key
    question: Can I change an existing language's key?
  - id: deleteLanguage
    intent: Delete a language from the project
    question: What happens to translations when I delete a language?
  phrasing_ops: 4
  slug: simplelocalize-languages-api
- baseURL: https://api.simplelocalize.io
  baseurl_source: declared
  description: Manage translation projects
  name: SimpleLocalize Projects API
  phrasing_intents:
  - id: listProjects
    intent: List translation projects
    question: Which translation projects do I have set up?
  - id: createProject
    intent: Create a translation project
    question: How do I create a new project to translate my app?
  phrasing_ops: 2
  slug: simplelocalize-projects-api
- baseURL: https://api.simplelocalize.io
  baseurl_source: declared
  description: Publish translations to CDN environments
  name: SimpleLocalize Publication API
  phrasing_intents:
  - id: publishTranslations
    intent: Publish translations to CDN
    question: How do I push my translations to the production CDN?
  phrasing_ops: 1
  slug: simplelocalize-publication-api
- baseURL: https://api.simplelocalize.io
  baseurl_source: declared
  description: Manage translation strings across languages and namespaces
  name: SimpleLocalize Translations API
  phrasing_intents:
  - id: listTranslations
    intent: List translations
    question: Which translations are missing a review?
  - id: createOrUpdateTranslation
    intent: Create or update a translation
    question: How do I add a new translation for a language?
  phrasing_ops: 2
  slug: simplelocalize-translations-api
artifact_total: 41
collections:
- collection_type: postman
  name: SimpleLocalize Customers API
  slug: postman-simplelocalize-customers-api
- collection_type: postman
  name: SimpleLocalize Customers Export API
  slug: postman-simplelocalize-export-api
- collection_type: postman
  name: SimpleLocalize Customers Import API
  slug: postman-simplelocalize-import-api
- collection_type: postman
  name: SimpleLocalize Customers Languages API
  slug: postman-simplelocalize-languages-api
- collection_type: postman
  name: SimpleLocalize Customers Projects API
  slug: postman-simplelocalize-projects-api
- collection_type: postman
  name: SimpleLocalize Customers Publication API
  slug: postman-simplelocalize-publication-api
- collection_type: postman
  name: SimpleLocalize Customers Translations API
  slug: postman-simplelocalize-translations-api
- collection_type: open
  name: SimpleLocalize Customers API
  slug: open-simplelocalize-customers-api
- collection_type: open
  name: SimpleLocalize Customers Export API
  slug: open-simplelocalize-export-api
- collection_type: open
  name: SimpleLocalize Customers Import API
  slug: open-simplelocalize-import-api
- collection_type: open
  name: SimpleLocalize Customers Languages API
  slug: open-simplelocalize-languages-api
- collection_type: open
  name: SimpleLocalize Customers Projects API
  slug: open-simplelocalize-projects-api
- collection_type: open
  name: SimpleLocalize Customers Publication API
  slug: open-simplelocalize-publication-api
- collection_type: open
  name: SimpleLocalize Customers Translations API
  slug: open-simplelocalize-translations-api
- collection_type: open
  name: SimpleLocalize API
  slug: open-simplelocalize
common:
- group: commercial
  href: https://artifacts.apis.io/simplelocalize/plans/simplelocalize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simplelocalize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simplelocalize/rate-limits/simplelocalize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simplelocalize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simplelocalize/finops/simplelocalize-finops.yml
  title: ''
  type: FinOps
  url: finops/simplelocalize-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/simplelocalize/overview
- group: agent
  href: https://artifacts.apis.io/simplelocalize/agentic-access/simplelocalize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simplelocalize-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/simplelocalize/security/simplelocalize-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simplelocalize-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simplelocalize/security/simplelocalize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplelocalize-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/simplelocalize/authentication/simplelocalize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simplelocalize-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/simplelocalize
- group: company
  title: ''
  type: Website
  url: https://simplelocalize.io/
- group: docs
  title: ''
  type: Documentation
  url: https://simplelocalize.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://simplelocalize.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://simplelocalize.io/blog/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/simplelocalize
- group: build
  title: ''
  type: CLI
  url: https://github.com/simplelocalize/simplelocalize-cli
- group: build
  title: ''
  type: GithubAction
  url: https://github.com/simplelocalize/github-action-cli
- group: build
  title: ''
  type: VSCodeExtension
  url: https://github.com/simplelocalize/vscode-simplelocalize
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/simplelocalize/simplelocalize-mcp-server
- group: build
  title: ''
  type: SDKs
  url: https://github.com/simplelocalize/simplelocalize-cli-npm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simplelocalize.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplelocalize.io/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://simplelocalize.io/integrations/
- group: other
  href: https://artifacts.apis.io/simplelocalize/privacy/simplelocalize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simplelocalize-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/simplelocalize/simplelocalize-agent-plugin
created: '2025-02-08'
description: SimpleLocalize is a web-based translation management platform that helps small and growing teams save time on handling localization files and translation strings. It provides a REST API for managing translations, languages, projects, and customers, along with integrations for CI/CD pipelines, frameworks, and AI-powered tools.
examples:
- key_count: 4
  name: SimpleLocalize Create Translation Example
  slug: simplelocalize-create-translation-example
- key_count: 4
  name: SimpleLocalize List Translations Example
  slug: simplelocalize-list-translations-example
finops:
- has_sources: true
  method: derived
  name: SimpleLocalize Finops
  primary_unit: +25 team members
  service_category: ''
  slug: simplelocalize-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simplelocalize.png
json_schemas:
- name: SimpleLocalize Language
  property_count: 2
  slug: simplelocalize-language
- name: SimpleLocalize Project
  property_count: 6
  slug: simplelocalize-project
- name: SimpleLocalize Translation
  property_count: 7
  slug: simplelocalize-translation
json_structures:
- name: SimpleLocalize Translation Structure
  property_count: 0
  slug: simplelocalize-translation-structure
jsonld:
- class_count: 17
  name: Simplelocalize Context
  property_count: 3
  slug: simplelocalize-context
layout: provider
modified: '2026-05-19'
name: SimpleLocalize
nav: Providers
network: true
overview: 'SimpleLocalize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Customers API, Export API, Import API, and 7 more. Tagged areas include Localization, Translation, and Internationalization.


  The SimpleLocalize catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SimpleLocalize''s developer surface includes authentication, documentation, pricing, engineering blog, CLI, and 19 more developer resources.'
plans:
- name: SimpleLocalize Plans Pricing
  plan_count: 5
  slug: simplelocalize-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: SimpleLocalize Rate Limits
  slug: simplelocalize-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SimpleLocalize — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: simplelocalize-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: SimpleLocalize API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: simplelocalize-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 28
    catalog_earned: 61.3
    catalog_earned_first_party: 12.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 9.8
    contract_quality: 68.5
    developer_ergonomics: 47.0
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/simplelocalize/simplelocalize-2026-06-20T193932.png
security:
- kind: authentication
  name: SimpleLocalize Authentication
  slug: simplelocalize-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: SimpleLocalize Domain Security
  slug: simplelocalize-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SimpleLocalize Vulnerability Disclosure
  slug: simplelocalize-vulnerability-disclosure
  summary_line: no policy recorded
slug: simplelocalize
tags:
- Localization
- Translation
- Internationalization
website: https://simplelocalize.io/
---
