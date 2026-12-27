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
  band: human-only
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Full REST API for the Flywheel platform, covering the container hierarchy (groups, projects, subjects, sessions, acquisitions, files, analyses), gears and jobs, users and permissions, and search. Docu
  name: Flywheel Core API
  slug: flywheel-core-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://flywheel.io/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://flywheel.io/resources/blog/feed/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flywheel.io/Developer_Guides/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flywheel.io/Developer_Guides/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.flywheel.io/latest/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.flywheel.io/latest/tags/16.19.2/python/getting_started_new.html
- group: auth
  href: https://artifacts.apis.io/flywheel/authentication/flywheel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flywheel-authentication.yml
- group: build
  href: https://artifacts.apis.io/flywheel/packages/flywheel-packages.yml
  title: ''
  type: Packages
  url: packages/flywheel-packages.yml
- group: build
  href: https://artifacts.apis.io/flywheel/packages/flywheel-packages.yml
  title: ''
  type: SDKs
  url: packages/flywheel-packages.yml
- group: build
  href: https://artifacts.apis.io/flywheel/cli/flywheel-cli.yml
  title: ''
  type: CLI
  url: cli/flywheel-cli.yml
- group: design
  href: https://artifacts.apis.io/flywheel/data-model/flywheel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flywheel-data-model.yml
- group: design
  href: https://artifacts.apis.io/flywheel/conventions/flywheel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flywheel-conventions.yml
- group: design
  href: https://artifacts.apis.io/flywheel/lifecycle/flywheel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flywheel-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/flywheel/lifecycle/flywheel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flywheel-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/flywheel/changelog/flywheel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flywheel-changelog.yml
- group: design
  href: https://artifacts.apis.io/flywheel/conformance/flywheel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flywheel-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flywheel.io/compliance/
- group: auth
  href: https://artifacts.apis.io/flywheel/security/flywheel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flywheel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flywheel/security/flywheel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flywheel-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/flywheel/well-known/flywheel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flywheel-well-known.yml
- group: agent
  href: https://artifacts.apis.io/flywheel/llms/flywheel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flywheel-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://forum.flywheel.io
- group: company
  title: ''
  type: Blog
  url: https://flywheel.io/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flywheel-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flywheel.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flywheel.io/terms/
- group: company
  title: ''
  type: Website
  url: https://flywheel.io
- group: other
  href: https://artifacts.apis.io/flywheel/privacy/flywheel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flywheel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flywheel/compliance/flywheel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flywheel-compliance.yml
created: '2026-07-17'
description: Flywheel is a medical imaging data management and AI development platform for biomedical research, clinical trials, and medical device R&D. It securely ingests, organizes, de-identifies, processes, and analyzes imaging data (DICOM, NIfTI, and more) in a strict container hierarchy (Group, Project, Subject, Session, Acquisition, File, Analysis) and automates workflows with reusable plug-in applications called Gears. Developers integrate through a per-instance REST API documented with Swagger, an official Python SDK, a command line interface, and an open-source Developer Toolkit (fw-client, fw-file, fw-gear, fw-curation, fw-classification). Flywheel is HIPAA, SOC 2/SOC 3, GDPR, and 21 CFR Part 11 compliant. Surfaced as an 8vc portfolio company and enriched by the API Evangelist pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flywheel.png
layout: provider
modified: '2026-10-06'
name: Flywheel
nav: Providers
network: true
overview: 'Flywheel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Imaging, Healthcare, Data Management, and Machine Learning.


  Flywheel''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, CLI, changelog, and 22 more developer resources.'
random_paper: 24
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 12.1
      score: 16.6
      weight: 0.15
    base: 33.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.96
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 34.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flywheel/flywheel-2026-07-25T214857.png
security:
- kind: authentication
  name: Flywheel Authentication
  slug: flywheel-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Flywheel Domain Security
  slug: flywheel-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Flywheel Trust Center
  slug: flywheel-trust-center
  summary_line: HIPAA, SOC 2, SOC 3, GDPR, 21 CFR Part 11, IRB
slug: flywheel
tags:
- Company
- Medical Imaging
- Healthcare
- Data Management
- Machine Learning
- Research
- DICOM
- Life Sciences
website: https://flywheel.io
---
