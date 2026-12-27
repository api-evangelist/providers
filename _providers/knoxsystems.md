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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/knoxsystems/plans/knoxsystems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/knoxsystems-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://knoxsystems.com
- group: company
  title: ''
  type: About
  url: https://knoxsystems.com/about
- group: other
  title: ''
  type: Platform
  url: https://knoxsystems.com/platform
- group: company
  title: ''
  type: Blog
  url: https://knoxsystems.com/knox-news
- group: commercial
  title: ''
  type: Pricing
  url: https://knoxsystems.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://knoxsystems.com/policies/privacy-policy
- group: auth
  title: Report a vulnerability to Knox Systems
  type: Security
  url: mailto:support@knoxsystems.com?subject=Vulnerability%20Report%20Submission
- group: auth
  href: https://artifacts.apis.io/knoxsystems/security/knoxsystems-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/knoxsystems-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/knoxsystems/security/knoxsystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knoxsystems-domain-security.yml
- group: design
  href: https://artifacts.apis.io/knoxsystems/conformance/knoxsystems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knoxsystems-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://knoxsystems.com/platform
- group: agent
  href: https://artifacts.apis.io/knoxsystems/llms/knoxsystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knoxsystems-llms.txt
- group: other
  title: FedRAMP resource library
  type: Resources
  url: https://knoxsystems.com/resources
- group: other
  title: ''
  type: CaseStudies
  url: https://knoxsystems.com/customer-stories
- group: other
  title: ''
  type: Events
  url: https://knoxsystems.com/events
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/knox-systems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/knox-systems-inc/
- group: operate
  title: ''
  type: ContactSales
  url: https://knoxsystems.com/book-a-meeting
- group: other
  href: https://artifacts.apis.io/knoxsystems/privacy/knoxsystems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/knoxsystems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/knoxsystems/compliance/knoxsystems-compliance.yml
  title: ''
  type: Attestations
  url: compliance/knoxsystems-compliance.yml
created: '2026-07-17'
description: Knox Systems is a federal cloud compliance and managed-security company that provides an accelerated path to FedRAMP authorization for SaaS and AI vendors selling into the U.S. government, marketed as "FedRAMP in 90 days for 90% less." Its platform combines a pre-authorized FedRAMP boundary, a deployable Landing Zone, hardened images, and Knox AI — a continuous-monitoring and automated remediation engine trained on federal audit data — running across AWS, Azure, and GCP at FedRAMP Moderate, FedRAMP High, and DISA Impact Level 4. Vendors inherit Knox's authorization and controls rather than pursuing an independent ATO, and Knox reports 15+ authorizations to operate across federal and DoD agencies including DHS, FEMA, the Marine Corps, Treasury, and the VA. Knox Systems is a private company backed by Felicis, and operates a partner-led business rather than a public developer API program — as of this enrichment pass it publishes no public API, developer portal, SDKs, or API documentation.
image: https://cdn.prod.website-files.com/6795d8efb385360bc692d663/686aa5134fc3fa66790ecbdc_KNOX%20Logo%20KO.svg
layout: provider
modified: '2026-07-19'
name: Knox Systems
nav: Providers
network: true
overview: 'Knox Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Security, Government, and FedRAMP.


  Knox Systems'' developer surface includes engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Knox Systems Plans Pricing
  plan_count: 1
  slug: knoxsystems-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 13.3
      score: 25.5
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fisma
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knoxsystems/knoxsystems-2026-07-25T224019.png
security:
- kind: domain-security
  name: Knox Systems Domain Security
  slug: knoxsystems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Knox Systems Vulnerability Disclosure
  slug: knoxsystems-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: knoxsystems
tags:
- Company
- Compliance
- Security
- Government
- FedRAMP
- Cloud
- Artificial Intelligence
- Public Sector
- Governance
- Managed Service
website: https://knoxsystems.com
---
