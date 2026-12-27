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
- group: company
  title: ''
  type: BlogRSS
  url: https://conexiom.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.conexiom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.conexiom.com/knowledge-base
- group: operate
  title: ''
  type: Support
  url: https://help.conexiom.com/knowledge-base
- group: company
  title: ''
  type: Blog
  url: https://conexiom.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conexiom.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://cta-redirect.hubspot.com/cta/redirect/24432114/d827b37d-4633-4e27-98df-cb9f04a22bdf
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conexiom.com/
- group: auth
  title: ''
  type: Compliance
  url: https://conexiom.com/platform/data-security-and-privacy
- group: build
  title: ''
  type: Integrations
  url: https://help.conexiom.com/knowledge-base/integrations
- group: operate
  href: https://artifacts.apis.io/conexiom/changelog/conexiom-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/conexiom-changelog.yml
- group: design
  href: https://artifacts.apis.io/conexiom/lifecycle/conexiom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conexiom-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/conexiom/conformance/conexiom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conexiom-conformance.yml
- group: auth
  href: https://artifacts.apis.io/conexiom/security/conexiom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conexiom-domain-security.yml
- group: other
  href: https://artifacts.apis.io/conexiom/privacy/conexiom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conexiom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conexiom/compliance/conexiom-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conexiom-compliance.yml
created: '2026-07-17'
description: Conexiom is an AI-powered sales order and invoice automation platform for manufacturers and distributors. It captures order and document data from any format (PDFs, Excel, email bodies, scans, and handwritten notes), validates and corrects it against ERP systems, and pushes clean, touchless transactions into a customer's order-management workflow. The platform surfaces its own document API (retrieving document lists and attachments) and a set of ERP integrations, documented in an authenticated help center rather than a public developer portal. Conexiom is backed by ICONIQ Capital and runs on Microsoft Azure with a SOC 2 Type II and GDPR-aligned security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/conexiom.png
layout: provider
modified: '2026-10-06'
name: Conexiom
nav: Providers
network: true
overview: 'Conexiom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Software, Order Automation, Invoice Automation, and Document Processing.


  Conexiom''s developer surface includes documentation, support, engineering blog, changelog, and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 17.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 18.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conexiom/conexiom-2026-07-25T210240.png
security:
- kind: domain-security
  name: Conexiom Domain Security
  slug: conexiom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conexiom
tags:
- Company
- Enterprise Software
- Order Automation
- Invoice Automation
- Document Processing
- Supply Chain
- ERP Integration
- Manufacturing
- Distribution
website: https://www.conexiom.com/
---
