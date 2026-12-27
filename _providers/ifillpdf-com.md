---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Analyze, label, update, and fill PDFs with iFillPDF.
  name: iFillPDF API
  slug: ifillpdf-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/ifillpdf-com/rules/ifillpdf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ifillpdf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ifillpdf-com/json-ld/ifillpdf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ifillpdf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ifillpdf-com/vocabulary/ifillpdf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ifillpdf-com-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/ifillpdf-com/plans/ifillpdf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ifillpdf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ifillpdf-com/data-model/ifillpdf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ifillpdf-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ifillpdf-com/changelog/ifillpdf-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ifillpdf-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/ifillpdf-com/errors/ifillpdf-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ifillpdf-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ifillpdf-com/conformance/ifillpdf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ifillpdf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ifillpdf-com/llms/ifillpdf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifillpdf-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ifillpdf-com/well-known/ifillpdf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ifillpdf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ifillpdf-com/hosts/ifillpdf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifillpdf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ifillpdf-com/vendors/ifillpdf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ifillpdf-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ifillpdf.com/en/tools/legal-notice-pdf
- group: operate
  title: ''
  type: Support
  url: https://www.ifillpdf.com/help
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ifillpdf.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.ifillpdf.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.ifillpdf.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.ifillpdf.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.ifillpdf.com/developers
- group: auth
  href: https://artifacts.apis.io/ifillpdf-com/security/ifillpdf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifillpdf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ifillpdf.com/
created: '2026-11-12'
description: iFillPDF provides an online platform that allows users to fill, edit, and sign PDF forms directly in the browser. The service supports automatic detection of text fields, checkboxes, and signature lines, even on scanned documents. Users can create fillable PDFs, store completed forms securely within the EU, and download them for free. The platform offers multilingual support and integrates eIDAS‑compliant electronic signatures, catering to both personal and business needs.
image: https://www.ifillpdf.com/og?title=Remplir%20un%20PDF%20en%20ligne%20gratuitement%2C%20m%C3%AAme%20scann%C3%A9%20%7C%20iFillPDF&v=2026-07-29
jsonld:
- class_count: 27
  name: Ifillpdf Com Context
  property_count: 68
  slug: ifillpdf-com-context
layout: provider
modified: '2026-11-12'
name: iFillPDF
nav: Providers
network: true
overview: 'iFillPDF publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Form Filling, E-Signature, Multilingual, and EUDataProtection.


  The iFillPDF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  iFillPDF''s developer surface includes changelog, support, pricing, engineering blog, API reference, and 16 more developer resources.'
plans:
- name: iFillPDF Plans Pricing
  plan_count: 2
  slug: ifillpdf-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: iFillPDF API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 2
  slug: ifillpdf-com-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 17.5
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ifillpdf-com/ifillpdf-com-2026-12-08T215907.png
security:
- kind: domain-security
  name: iFillPDF Domain Security
  slug: ifillpdf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ifillpdf-com
tags:
- PDF
- Form Filling
- E-Signature
- Multilingual
- EUDataProtection
- Company
website: https://ifillpdf.com/
---
