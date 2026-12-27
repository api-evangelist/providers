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
artifact_total: 10
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bechtel.com/media/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bechtel.com/media/blog/feed/
- group: auth
  href: https://artifacts.apis.io/bechtel/security/bechtel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bechtel-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bechtel-corporation
- group: company
  title: ''
  type: Website
  url: https://www.bechtel.com/
- group: other
  title: ''
  type: Suppliers
  url: https://www.bechtel.com/suppliers/
- group: other
  title: ''
  type: Subcontractors
  url: https://www.bechtel.com/suppliers/become-a-bechtel-subcontractor/
- group: other
  title: ''
  type: Projects
  url: https://www.bechtel.com/projects/
- group: company
  title: ''
  type: Careers
  url: https://www.bechtel.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bechtel.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bechtel.com/terms-of-use/
- group: operate
  title: ''
  type: Contact
  url: https://www.bechtel.com/contact-us/
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: commercial
  href: https://artifacts.apis.io/bechtel/terms/bechtel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bechtel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bechtel/privacy/bechtel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bechtel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bechtel/eligibility/bechtel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bechtel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bechtel/ai-preferences/bechtel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bechtel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bechtel/data-license/bechtel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bechtel-data-license.yml
created: '2026-05-05'
description: Bechtel is one of the largest privately held engineering, procurement, and construction (EPC) companies in the world. Bechtel does not publish a public developer portal; technology integration is delivered through project-specific data exchanges with owners, joint-venture partners, and subcontractors, the Bechtel supplier portal, and industry-standard construction data exchange formats (IFC, COBie, CDE) over secure project-management platforms.
features:
- description: Bechtel delivers large-scale energy, mining, infrastructure, and defense projects under engineering-procurement-construction contracts.
  name: EPC Project Delivery
- description: Registered suppliers and subcontractors transact with Bechtel through a managed supplier portal covering qualification, RFPs, purchase orders, and invoicing.
  name: Supplier Portal
- description: Each major project operates a Common Data Environment (CDE) where owners, engineers, contractors, and subs exchange drawings, models, RFIs, submittals, and change orders.
  name: Project Common Data Environments
- description: Building Information Modeling deliverables are exchanged in IFC, COBie, and proprietary platform formats with project stakeholders.
  name: BIM and IFC Models
- description: Bechtel performs work for the US Department of Energy, Department of Defense, and the UK Ministry of Defence under controlled programs.
  name: Defense and Government Work
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bechtel.png
layout: provider
modified: '2026-10-06'
name: Bechtel
nav: Providers
network: true
overview: 'Bechtel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Engineering, Infrastructure, and Energy.


  Bechtel''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 13.2
      score: 14.8
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bechtel/bechtel-2026-06-20T173113.png
security:
- kind: domain-security
  name: Bechtel Domain Security
  slug: bechtel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bechtel
tags:
- Construction
- Engineering
- Infrastructure
- Energy
use_cases:
- description: Owners engage Bechtel to plan, engineer, procure, construct, and commission large capital assets.
  name: Major Capital Project Delivery
- description: Suppliers and subcontractors register with Bechtel and exchange commercial documents through the supplier portal.
  name: Supplier and Subcontractor Onboarding
- description: Bechtel acts as owner's engineer or program management contractor on multi-party programs such as megaprojects and infrastructure rollouts.
  name: Owner Engineering and PMC
- description: Bechtel decommissions nuclear, defense, and industrial facilities and remediates impacted sites under regulated programs.
  name: Decommissioning and Environmental Remediation
website: https://www.bechtel.com/
---
