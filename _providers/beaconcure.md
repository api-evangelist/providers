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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A REST API over Verify's near real-time quality-control data. Beaconcure documents it as resource-oriented, accepting form-encoded request bodies and returning JSON (or CSV on request) with standard H
  name: Beaconcure Verify API
  slug: beaconcure-verify-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://beaconcure.com/
- group: docs
  title: ''
  type: Documentation
  url: https://beaconcure.com/api/
- group: company
  title: ''
  type: Blog
  url: https://beaconcure.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://beaconcure.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Beaconcure-Inc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beaconcure.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beaconcure.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/beaconcure/authentication/beaconcure-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beaconcure-authentication.yml
- group: design
  href: https://artifacts.apis.io/beaconcure/conventions/beaconcure-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beaconcure-conventions.yml
- group: design
  href: https://artifacts.apis.io/beaconcure/lifecycle/beaconcure-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beaconcure-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/beaconcure/security/beaconcure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beaconcure-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/beaconcure/llms/beaconcure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beaconcure-llms.txt
- group: commercial
  href: https://artifacts.apis.io/beaconcure/terms/beaconcure-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beaconcure-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beaconcure/privacy/beaconcure-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beaconcure-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beaconcure/eligibility/beaconcure-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beaconcure-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beaconcure/ai-preferences/beaconcure-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beaconcure-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beaconcure/data-license/beaconcure-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beaconcure-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: The public Verify API page describes the REST surface in prose but issues no reference — each customer gets a unique API version and endpoint URL from Beaconcure's customer success team, reachable only from an IP allowlist supplied at onboarding.
  evidence:
  - status: 200
    url: https://beaconcure.com/api/
  - status: 404
    url: https://beaconcure.com/openapi.json
  - status: 404
    url: https://beaconcure.com/docs
  - status: 404
    url: https://beaconcure.com/llms.txt
  - status: 404
    url: https://beaconcure.com/.well-known/agent-card.json
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: Beaconcure is a clinical data technology company whose AI-enabled platform, Verify, automates the statistical analysis and reporting workflow for biometrics teams running clinical trials. Verify converts static Tables, Listings and Figures (TLFs) into machine-readable form and runs format, reference, within-table and cross-table validation checks, tracks quality-control progress in a shared review workspace, and captures every fix in an inspection-ready audit trail across its Essentials, Validate and Generate modules. Beaconcure also documents a customer-scoped Verify REST API that exposes near real-time QC data — deliverables, projects, protocols, users, files, suspected and verified outputs, and discrepancies — as JSON or CSV, though each customer receives a unique API version and endpoint behind an IP allowlist. Founded in Israel with US headquarters in Boston, the company works with top-10 pharmaceutical companies and contract research organizations.
image: https://beaconcure.com/wp-content/uploads/2025/06/Artboard-1-copy-e1749721689852.png
layout: provider
modified: '2026-08-06'
name: Beaconcure
nav: Providers
network: true
overview: 'Beaconcure is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Clinical Data, Life Sciences, and Pharmaceuticals.


  Beaconcure''s developer surface includes documentation, engineering blog, support, authentication, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 12.1
      score: 11.2
      weight: 0.15
    base: 18.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beaconcure/beaconcure-2026-08-07T162233.png
security:
- kind: authentication
  name: Beaconcure Authentication
  slug: beaconcure-authentication
  summary_line: apiKey/ipAllowlist · 2 schemes
- kind: domain-security
  name: Beaconcure Domain Security
  slug: beaconcure-domain-security
  summary_line: TLSv1.3 · DMARC
slug: beaconcure
tags:
- Company
- Clinical Trials
- Clinical Data
- Life Sciences
- Pharmaceuticals
- Data Validation
- Quality Control
- Artificial Intelligence
- Biometrics
- Healthcare
website: https://beaconcure.com/
---
