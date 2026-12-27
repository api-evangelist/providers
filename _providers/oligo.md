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
  href: https://artifacts.apis.io/oligo/security/oligo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oligo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oligo.security
- group: docs
  title: ''
  type: Documentation
  url: https://support.oligo.security
- group: company
  title: ''
  type: Blog
  url: https://www.oligo.security/resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oligo.security/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oligo.security/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/oligo/terms/oligo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oligo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oligo/privacy/oligo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oligo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oligo/eligibility/oligo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oligo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oligo/ai-preferences/oligo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oligo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oligo/data-license/oligo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oligo-data-license.yml
created: '2026-07-17'
description: Oligo Security is a runtime security platform built for the AI era, giving security teams real-time visibility and protection across applications, cloud infrastructure, and AI systems. Oligo combines Cloud Application Detection and Response (CADR), runtime software composition analysis (SCA) and SBOM generation, container scanning, and AI security posture management to detect and stop attacks at the application layer before they spread. By observing which vulnerable code actually executes at runtime, Oligo proves exploitability and reduces vulnerability noise by up to 90-99%, letting teams prioritize the small fraction of findings that are truly reachable. The platform covers apps, workloads, hosts, and cloud infrastructure, and adds runtime protection for AI agents and models. Oligo is a portfolio company of Lightspeed Venture Partners and counts organizations such as Databricks, Salesforce, ServiceNow, Instacart, and Cresta among its customers. Its customer platform and API
  documentation are gated behind authentication; no public REST API, OpenAPI specification, SDK, CLI, or MCP server is published on the open web at the time of this enrichment pass.
image: https://oligo.security/favicon.ico
layout: provider
modified: '2026-07-20'
name: Oligo
nav: Providers
network: true
overview: 'Oligo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Runtime Security, and Cloud Security.


  Oligo''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oligo/oligo-2026-08-07T190117.png
security:
- kind: domain-security
  name: Oligo Domain Security
  slug: oligo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: oligo
tags:
- Company
- Security
- Application Security
- Runtime Security
- Cloud Security
- AI Security
- Vulnerability Management
- CADR
- SBOM
- Software Composition Analysis
website: https://oligo.security
---
