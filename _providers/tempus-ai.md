---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lens is Tempus' real-world multimodal data and agentic AI platform for life sciences and oncology drug development, providing exploration of one of the world's largest de-identified clinical and molec
  name: Tempus Lens
  slug: tempus-lens
- description: Tempus One is an AI clinical assistant giving oncology providers voice and text access to patient data, clinical-trial options, and treatment guidelines at the point of care. It is surfaced inside Tem
  name: Tempus One
  slug: tempus-one
- description: 'Tempus Hub is the smart physician platform where providers order diagnostic tests, get clinical context on a patient, and receive and review testing results. Access is via the Hub web application and '
  name: Tempus Hub
  slug: tempus-hub
- description: Tempus integrates genomic test ordering and results into clinical workflows using near real-time connections (HL7, FHIR) and batch data exchange, including an integration with Epic. These interfaces a
  name: Tempus EHR Integration
  slug: tempus-ehr-integration
artifact_total: 9
collections:
- collection_type: open
  name: Tempus AI
  slug: open-tempus-ai
common:
- group: operate
  href: https://artifacts.apis.io/tempus-ai/changelog/tempus-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tempus-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/tempus-ai/conformance/tempus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tempus-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/tempus-ai/hosts/tempus-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tempus-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/tempus-ai/integrations/tempus-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tempus-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tempus-ai/vendors/tempus-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tempus-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tempus-ai/security/tempus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempus-ai-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tempuslabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tempuslabs
- group: company
  title: ''
  type: Website
  url: https://www.tempus.com/
- group: commercial
  href: https://artifacts.apis.io/tempus-ai/plans/tempus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tempus-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tempus-ai/rate-limits/tempus-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tempus-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tempus-ai/finops/tempus-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/tempus-ai-finops.yml
- group: company
  title: ''
  type: About
  url: https://www.tempus.com/about-us/tempus-tech/next/
- group: company
  title: ''
  type: Investors
  url: https://www.tempus.com/oncology/genomic-profiling/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tempus.com/providers/
- group: company
  title: ''
  type: Blog
  url: https://www.tempus.com/news/
coverage:
  checked: '2026-12-19'
  detail: Tempus AI does not publish a public developer API; integrations are enterprise-only.
  evidence:
  - status: 200
    url: https://www.tempus.com/
  reason: no-developer-program
  state: none
created: '2026-06-20'
description: 'Tempus AI (NASDAQ: TEM) is a precision medicine company that has built one of the world''s largest libraries of de-identified clinical and molecular data, paired with an operating system to make that data accessible for diagnostics and research, starting with cancer. Its products span genomic profiling (xT / xR), AI-enabled clinical tools (Hub, One, Next), the Lens real-world data and agentic AI platform for life sciences, cardiology and radiology AI (ECG-AI, Pixel), and a consumer health app (Olivia). Tempus does not currently publish a self-serve, documented public developer API; integrations are delivered through enterprise and EHR channels (HL7 / FHIR, e.g. Epic) under partner agreements.'
finops:
- has_sources: true
  method: generated
  name: Tempus AI Finops
  primary_unit: ''
  service_category: Healthcare and Life Sciences
  slug: tempus-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tempus-ai.png
layout: provider
modified: '2026-08-08'
name: Tempus AI
nav: Providers
network: true
overview: 'Tempus AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs. Tagged areas include Precision Medicine, Genomics, Healthcare, Molecular Diagnostics, and Oncology.


  Tempus AI''s developer surface includes changelog, getting-started guide, engineering blog, and 13 more developer resources.'
plans:
- name: Tempus AI Plans Pricing
  plan_count: 1
  slug: tempus-ai-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Tempus AI Rate Limits
  slug: tempus-ai-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 12.1
      score: 4.4
      weight: 0.15
    base: 13.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.09
  coverage:
    artifact_dirs: 21
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 4.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 11.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tempus-ai/tempus-ai-2026-10-11T193014.png
security:
- kind: domain-security
  name: Tempus AI Domain Security
  slug: tempus-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tempus-ai
tags:
- Precision Medicine
- Genomics
- Healthcare
- Molecular Diagnostics
- Oncology
- Real-World Data
- Artificial Intelligence
- Diagnostics
website: https://www.tempus.com/
---
