---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The DNAnexus Platform API is a JSON-over-HTTPS API of roughly 206 documented methods. Each method is invoked with an HTTP POST to a route of the form /class-xxxx/method (for example /file-xxxx/describ
  name: DNAnexus Platform API
  slug: dnanexus-platform-api
- description: DNAnexus operates an OpenID Connect provider that lets third-party web applications sign users in with their DNAnexus Platform credentials. The provider publishes an OIDC discovery document at https:/
  name: DNAnexus OpenID Connect Provider
  slug: dnanexus-openid-connect-provider
artifact_total: 15
common:
- group: commercial
  href: https://artifacts.apis.io/dnanexus/plans/dnanexus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dnanexus-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.dnanexus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.dnanexus.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.dnanexus.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.dnanexus.com/developer/api/api-directory
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.dnanexus.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://community.dnanexus.com/s/
- group: company
  title: ''
  type: Blog
  url: https://blog.dnanexus.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.dnanexus.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dnanexus
- group: start
  title: ''
  type: Console
  url: https://platform.dnanexus.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://academy.dnanexus.com/billing-access-and-orgs/billing_and_pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.dnanexus.com/register
- group: start
  title: ''
  type: Login
  url: https://platform.dnanexus.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dnanexus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dnanexus.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dnanexus.com/
- group: operate
  href: https://artifacts.apis.io/dnanexus/changelog/dnanexus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dnanexus-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://documentation.dnanexus.com/release-notes
- group: design
  href: https://artifacts.apis.io/dnanexus/lifecycle/dnanexus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dnanexus-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dnanexus/authentication/dnanexus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dnanexus-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dnanexus/scopes/dnanexus-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dnanexus-scopes.yml
- group: design
  href: https://artifacts.apis.io/dnanexus/conventions/dnanexus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dnanexus-conventions.yml
- group: design
  href: https://artifacts.apis.io/dnanexus/conventions/dnanexus-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dnanexus-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dnanexus/rate-limits/dnanexus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dnanexus-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dnanexus/errors/dnanexus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dnanexus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dnanexus/errors/dnanexus-job-failure-reasons.yml
  title: ''
  type: ErrorCodes
  url: errors/dnanexus-job-failure-reasons.yml
- group: design
  href: https://artifacts.apis.io/dnanexus/data-model/dnanexus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dnanexus-data-model.yml
- group: build
  href: https://artifacts.apis.io/dnanexus/packages/dnanexus-packages.yml
  title: ''
  type: Packages
  url: packages/dnanexus-packages.yml
- group: build
  href: https://artifacts.apis.io/dnanexus/packages/dnanexus-packages.yml
  title: ''
  type: SDKs
  url: packages/dnanexus-packages.yml
- group: build
  href: https://artifacts.apis.io/dnanexus/cli/dnanexus-cli.yml
  title: ''
  type: CLI
  url: cli/dnanexus-cli.yml
- group: agent
  href: https://artifacts.apis.io/dnanexus/well-known/dnanexus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dnanexus-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dnanexus/well-known/dnanexus-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dnanexus-security.txt
- group: auth
  title: ''
  type: Security
  url: https://trust.dnanexus.com
- group: auth
  href: https://artifacts.apis.io/dnanexus/security/dnanexus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dnanexus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dnanexus/security/dnanexus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dnanexus-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.dnanexus.com/platform-security-compliance
- group: design
  href: https://artifacts.apis.io/dnanexus/conformance/dnanexus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dnanexus-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dnanexus/security/dnanexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dnanexus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dnanexus/llms/dnanexus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dnanexus-llms.txt
- group: agent
  href: https://artifacts.apis.io/dnanexus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/dnanexus/privacy/dnanexus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dnanexus-privacy-policy.yml
created: '2026-08-04'
description: DNAnexus operates a cloud-based precision health data platform for genomic and multi-omic research, clinical testing and biopharma R&D. The DNAnexus Platform exposes a documented HTTP API of roughly 206 JSON-over-HTTPS methods at api.dnanexus.com covering projects and data containers, files and other data objects, apps, applets, workflows and analyses, jobs and execution containers, organizations and users, the Omics Data Catalog, and Trusted Research Environments (TREs) with data access requests. Every call is an HTTP POST with a JSON body, authenticated with a bearer token, versioned through an optional DNAnexus-API header, and made idempotent through a documented nonce field on object- and job-creation methods. First-party client libraries ship for Python (dxpy), Java, Scala and C++, alongside the dx command-line client, dxfuse and dxda, and the platform is an OpenID Connect provider for third-party sign-in and for job identity tokens.
finops:
- has_sources: true
  method: derived
  name: DNAnexus Finops
  primary_unit: ''
  service_category: ''
  slug: dnanexus-finops
  template: true
image: https://www.dnanexus.com/hubfs/DNAnexus/Resources/DNAnexus_logo_headers-1.png
layout: provider
modified: '2026-08-04'
name: DNAnexus
nav: Providers
network: true
overview: 'DNAnexus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Genomics, Bioinformatics, Life Sciences, and Healthcare.


  DNAnexus'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, developer console, pricing, and 35 more developer resources.'
plans:
- name: DNAnexus Plans Pricing
  plan_count: 0
  slug: dnanexus-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 8
  name: DNAnexus Rate Limits
  slug: dnanexus-rate-limits
scopes:
- name: DNAnexus Scopes
  scope_count: 4
  slug: dnanexus-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.45
      facet: regulatory
      mean: 12.1
      score: 35.1
      weight: 0.15
    base: 40.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.25
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 71.5
    discoverability: 83.9
    operational_transparency: 61.9
  previous_composite: 44.3
  provenance:
    conformance: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 35.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dnanexus/dnanexus-2026-08-07T164443.png
security:
- kind: authentication
  name: DNAnexus Authentication
  slug: dnanexus-authentication
  summary_line: http/openIdConnect · 3 schemes
- kind: domain-security
  name: DNAnexus Domain Security
  slug: dnanexus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DNAnexus Vulnerability Disclosure
  slug: dnanexus-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: DNAnexus Trust Center
  slug: dnanexus-trust-center
  summary_line: ISO 27001, FedRAMP, GovRAMP, Cyber Essentials, Cyber Essentials Plus, HIPAA, PCI, EU-U.S. Data Privacy Framework, EcoVadis
skill_count: 5
skills:
- name: Authenticate against the DNAnexus Platform API and orient in a project
  slug: dnanexus-authenticate-and-orient
  url: https://artifacts.apis.io/dnanexus/skills/dnanexus-authenticate-and-orient.md
- name: Run a DNAnexus app and monitor the resulting job
  slug: dnanexus-run-an-app-and-monitor
  url: https://artifacts.apis.io/dnanexus/skills/dnanexus-run-an-app-and-monitor.md
- name: Search the DNAnexus platform and paginate the whole result set
  slug: dnanexus-search-with-pagination
  url: https://artifacts.apis.io/dnanexus/skills/dnanexus-search-with-pagination.md
- name: Submit and review a Trusted Research Environment data access request
  slug: dnanexus-tre-data-access-request
  url: https://artifacts.apis.io/dnanexus/skills/dnanexus-tre-data-access-request.md
- name: Upload a file into a DNAnexus project safely
  slug: dnanexus-upload-a-file
  url: https://artifacts.apis.io/dnanexus/skills/dnanexus-upload-a-file.md
slug: dnanexus
tags:
- Company
- Genomics
- Bioinformatics
- Life Sciences
- Healthcare
- Cloud Computing
- Data Platform
- Scientific Computing
- Precision Medicine
- Clinical Research
website: https://www.dnanexus.com/
---
