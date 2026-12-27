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
    cli: half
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The collections service of the CIONIC research platform. Path-versioned REST endpoints under /c/v{version}/{org}/ covering studies, protocols and protocol versions, collections and their files, stream
  name: CIONIC Research Platform API
  slug: research-platform-api
- description: The accounts service of the CIONIC research platform. Path-versioned REST endpoints under /a/v{version}/ covering account lookup and creation, the /accounts/@me self endpoint, downloadable access toke
  name: CIONIC Accounts API
  slug: accounts-api
artifact_total: 4
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cionicwear/cionic-data/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/cionicwear/cionic-data/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.cionic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cionic.com/platform
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/cionicwear/cionic-data/blob/main/README.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/cionicwear/cionic-data/blob/main/scripts/README.md
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cionicwear/cionic-data
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cionicwear
- group: operate
  title: ''
  type: Support
  url: https://support.cionic.com/
- group: company
  title: ''
  type: Blog
  url: https://go.cionic.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://go.cionic.com/rss.xml
- group: start
  title: ''
  type: SignUp
  url: https://cionic.com/a
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cionic.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cionic.com/legal/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.cionic.com/legal/data-disclosure
- group: build
  href: https://artifacts.apis.io/cionic/packages/cionic-packages.yml
  title: ''
  type: Packages
  url: packages/cionic-packages.yml
- group: build
  href: https://artifacts.apis.io/cionic/packages/cionic-packages.yml
  title: ''
  type: SDKs
  url: packages/cionic-packages.yml
- group: build
  href: https://artifacts.apis.io/cionic/cli/cionic-cli.yml
  title: ''
  type: CLI
  url: cli/cionic-cli.yml
- group: auth
  href: https://artifacts.apis.io/cionic/authentication/cionic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cionic-authentication.yml
- group: design
  href: https://artifacts.apis.io/cionic/conventions/cionic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cionic-conventions.yml
- group: design
  href: https://artifacts.apis.io/cionic/errors/cionic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cionic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cionic/lifecycle/cionic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cionic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cionic/conformance/cionic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cionic-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cionic/security/cionic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cionic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cionic/llms/cionic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cionic-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cionic/terms/cionic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cionic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cionic/privacy/cionic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cionic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cionic/compliance/cionic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cionic-compliance.yml
- group: other
  href: https://artifacts.apis.io/cionic/eligibility/cionic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cionic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cionic/data-license/cionic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cionic-data-license.yml
created: '2026-08-09'
description: CIONIC Inc. is a neurotechnology company in Scotts Valley, California, founded in 2018 by Jeremiah Robison, that builds "bionic clothing" for people with neurological conditions that affect walking. Its flagship product, the FDA-cleared Cionic Neural Sleeve, combines inertial and surface-EMG sensing with functional electrical stimulation to analyze gait and assist dorsiflexion in conditions such as foot drop, multiple sclerosis, stroke and cerebral palsy. Alongside the consumer device CIONIC operates a research platform — the Cionic Research Kit — offering on-body hardware, iOS and Android collection apps, a web research portal for study and protocol management, a hosted JupyterLab analysis environment, and HIPAA-compliant participant data infrastructure. The company publishes an open-source Python client and command-line tooling for that platform's REST APIs, but the API reference and machine-readable contract itself sit behind a researcher account.
image: https://static.cionic.com/www/images/logo_green.svg
layout: provider
modified: '2026-08-09'
name: CIONIC
nav: Providers
network: true
overview: 'CIONIC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Medical Devices, Wearables, and Neurotechnology.


  CIONIC''s developer surface includes documentation, getting-started guide, support, engineering blog, signup flow, CLI, authentication, and 23 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    - against: base
      contribution: -3.1
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 30.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.55
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 66.1
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 28.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cionic/cionic-2026-09-02T145037.png
security:
- kind: authentication
  name: CIONIC Authentication
  slug: cionic-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: CIONIC Domain Security
  slug: cionic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cionic
tags:
- Company
- Health
- Medical Devices
- Wearables
- Neurotechnology
- Research
- Clinical Research
- Biomechanics
- Rehabilitation
- Digital Health
website: https://www.cionic.com/
---
