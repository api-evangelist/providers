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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://cli.formbio.com
  baseurl_source: declared
  description: The Form Bio API API from Form Bio — 1 operation(s) for form bio api.
  name: Form Bio Form Bio API
  slug: form-bio-form-bio-api-api
- baseURL: https://cli.formbio.com
  baseurl_source: declared
  description: The Public API from Form Bio — 1 operation(s) for public.
  name: Form Bio Public API
  slug: form-bio-public-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/form-bio/rules/form-bio-rules.yml
  title: ''
  type: Spectral
  url: rules/form-bio-rules.yml
- group: build
  href: https://artifacts.apis.io/form-bio/cli/form-bio-cli.yml
  title: ''
  type: CLI
  url: cli/form-bio-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.formbio.com/
- group: design
  href: https://artifacts.apis.io/form-bio/conformance/form-bio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/form-bio-conformance.yml
- group: other
  href: https://artifacts.apis.io/form-bio/hosts/form-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/form-bio-hosts.yml
- group: other
  href: https://artifacts.apis.io/form-bio/vendors/form-bio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/form-bio-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.formbio.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://docs.formbio.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.form.bio/creating-new-projects
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/formbio
- group: auth
  href: https://artifacts.apis.io/form-bio/security/form-bio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/form-bio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/form-bio/security/form-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/form-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.formbio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.formbio.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.formbio.com/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/form-bio/terms/form-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/form-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/form-bio/privacy/form-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/form-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/form-bio/eligibility/form-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/form-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/form-bio/ai-preferences/form-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/form-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/form-bio/data-license/form-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/form-bio-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.formbio.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Form Bio is an AI‑driven biotech company focused on accelerating the development of genetic medicines and genome engineering solutions. Leveraging proprietary AI platforms, Form Bio provides end‑to‑end services from vector design and optimization to manufacturing analytics, helping partners de‑risk and accelerate therapeutic programs across human and animal health.
image: https://cdn.prod.website-files.com/68f288490cb3cdefe2f4a51f/69039e70a649d722ba8c909c_homepage-og.jpg
layout: provider
modified: '2026-10-12'
name: Form Bio
nav: Providers
network: true
overview: 'Form Bio is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Form Bio API and Public API. Tagged areas include Company, Biotechnology, Artificial Intelligence, Genetic Medicine, and Genome Engineering.


  The Form Bio catalog on APIs.io includes 1 Spectral governance ruleset.


  Form Bio''s developer surface includes CLI, documentation, and 18 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Form Bio API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: form-bio-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 32.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.16
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 73.9
    contract_governance: 18.2
    contract_quality: 13.1
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 32.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/form-bio/form-bio-2026-11-03T132235.png
security:
- kind: domain-security
  name: Form Bio Domain Security
  slug: form-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Form Bio Trust Center
  slug: form-bio-trust-center
  summary_line: SOC 2, ISO 27001
slug: form-bio
tags:
- Company
- Biotechnology
- Artificial Intelligence
- Genetic Medicine
- Genome Engineering
website: https://www.formbio.com
---
