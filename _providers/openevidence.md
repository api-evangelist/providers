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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 12
common:
- group: auth
  title: ''
  type: Security
  url: https://www.openevidence.com/security
- group: agent
  href: https://artifacts.apis.io/openevidence/llms/openevidence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openevidence-llms.txt
- group: auth
  href: https://artifacts.apis.io/openevidence/well-known/openevidence-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openevidence-security.txt
- group: agent
  href: https://artifacts.apis.io/openevidence/well-known/openevidence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openevidence-well-known.yml
- group: other
  href: https://artifacts.apis.io/openevidence/hosts/openevidence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openevidence-hosts.yml
- group: build
  href: https://artifacts.apis.io/openevidence/integrations/openevidence-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openevidence-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openevidence/vendors/openevidence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openevidence-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openevidence.com/
- group: auth
  href: https://artifacts.apis.io/openevidence/security/openevidence-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openevidence-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openevidence/security/openevidence-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openevidence-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openevidence/security/openevidence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openevidence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openevidence.com/
- group: start
  title: ''
  type: Signup
  url: https://www.openevidence.com/signup
- group: other
  title: ''
  type: Announcements
  url: https://www.openevidence.com/announcements
- group: company
  title: ''
  type: About
  url: https://www.openevidence.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.openevidence.com/announcements
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openevidence
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openevidence
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/openevidence
- group: company
  title: ''
  type: Partnerships
  url: ''
- group: company
  title: ''
  type: Investors
  url: ''
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: BusinessModel
  url: ''
- group: other
  title: ''
  type: Adoption
  url: ''
- group: other
  href: https://artifacts.apis.io/openevidence/compliance/openevidence-compliance.yml
  title: ''
  type: Attestations
  url: compliance/openevidence-compliance.yml
coverage:
  checked: '2026-12-10'
  detail: Docs at docs.openevidence.com require login, preventing access to any API specification.
  evidence:
  - status: 200
    url: https://docs.openevidence.com
  reason: auth-required
  state: gated
created: '2026-05-23'
description: OpenEvidence is a clinical decision-support search platform that uses generative AI grounded in peer-reviewed medical literature to answer clinical questions for verified clinicians. The product is free for U.S. licensed clinicians and is monetized through pharmaceutical advertising; partnerships include the New England Journal of Medicine, JAMA, NCCN, and the Cochrane Library. As of 2026 it serves more than 860,000 verified clinicians. OpenEvidence does not currently expose a public self-service developer API.
features:
- description: AI-powered medical search that returns answers grounded in peer-reviewed medical literature with inline citations.
  name: Evidence-Grounded Search
- description: Hands-free voice interface allowing clinicians to ask clinical questions and receive spoken, evidence-based answers across web and mobile.
  name: Voice Mode
- description: Real-time clinical intelligence delivered during the patient visit.
  name: Visits
- description: Generative-AI feature that supports medical coding workflows.
  name: AI Medical Coding
- description: Account access restricted to verified U.S. licensed healthcare professionals.
  name: Clinician Verification
- description: Available as web and mobile applications, free for verified clinicians.
  name: Mobile and Web
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openevidence.png
layout: provider
modified: '2026-05-23'
name: OpenEvidence
nav: Providers
network: true
overview: 'OpenEvidence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Clinical Decision Support, Medical AI, Generative AI, and Evidence-Based Medicine.


  OpenEvidence''s developer surface includes documentation, signup flow, engineering blog, authentication, and 16 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 12.1
      score: 17.9
      weight: 0.15
    base: 18.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 19.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openevidence/openevidence-2026-06-20T190957.png
security:
- kind: domain-security
  name: OpenEvidence Domain Security
  slug: openevidence-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OpenEvidence Vulnerability Disclosure
  slug: openevidence-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: OpenEvidence Trust Center
  slug: openevidence-trust-center
  summary_line: SOC 2, HIPAA
slug: openevidence
tags:
- Healthcare
- Clinical Decision Support
- Medical AI
- Generative AI
- Evidence-Based Medicine
- Search
- Voice
use_cases:
- description: Clinicians query OpenEvidence at the point of care for diagnostic, therapeutic, and management questions.
  name: Point-of-Care Decision Support
- description: Use by medical residents and trainees for evidence lookup.
  name: Medical Education
- description: AI medical coding workflows for revenue-cycle support.
  name: Coding and Documentation
website: https://www.openevidence.com/
---
