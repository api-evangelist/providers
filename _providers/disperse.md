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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/disperse/plans/disperse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/disperse-plans-pricing.yml
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/openspace/
- group: auth
  href: https://artifacts.apis.io/disperse/security/disperse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/disperse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/disperse/security/disperse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disperse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openspace.ai/
- group: company
  title: ''
  type: About
  url: https://www.openspace.ai/about/
- group: company
  title: ''
  type: Blog
  url: https://www.openspace.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.openspace.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openspace.ai/request-demo-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.openspace.ai/get-a-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openspace.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openspace.ai/tandc/
- group: auth
  title: ''
  type: Compliance
  url: https://security.openspace.ai/
- group: auth
  href: https://artifacts.apis.io/disperse/security/disperse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/disperse-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.openspace.ai/
- group: agent
  href: https://artifacts.apis.io/disperse/llms/disperse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disperse-llms.txt
created: '2026-07-17'
description: Disperse was a London-based construction technology company, backed by Northzone, that used computer vision and machine learning to turn 360-degree jobsite imagery into automated construction progress tracking and productivity analytics for general contractors. Disperse was acquired by OpenSpace in 2023 and its product line and team were folded into the OpenSpace Visual Intelligence Platform; the disperse.io domain now redirects to openspace.ai. OpenSpace, powered by Spatial AI, turns smartphone, 360-degree camera, and drone capture into real-time jobsite intelligence connecting the field and the office across documentation, coordination, progress tracking, BIM, and construction risk management. This API Evangelist profile tracks the combined OpenSpace surface as the live operating home of the Disperse lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/disperse.png
layout: provider
modified: '2026-07-18'
name: Disperse
nav: Providers
network: true
overview: 'Disperse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Construction, Construction Technology, and Computer Vision.


  Disperse''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Disperse Plans Pricing
  plan_count: 3
  slug: disperse-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 23.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.1
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 24.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/disperse/disperse-2026-07-25T212104.png
security:
- kind: domain-security
  name: Disperse Domain Security
  slug: disperse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Disperse Vulnerability Disclosure
  slug: disperse-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Disperse Trust Center
  slug: disperse-trust-center
  summary_line: SOC 2 Type 2, SOC 3, CSA STAR Level 1, GDPR, CCPA, CPRA, EU-US Data Privacy Framework, Swiss-US Data Privacy Framework, Cyber Essentials, Cyber Essentials Plus, Global CBPR, Global PRP, PDPA (Singapore), TX-RAMP
slug: disperse
tags:
- Company
- Enterprise
- Construction
- Construction Technology
- Computer Vision
- Machine Learning
- Reality Capture
- Progress Tracking
- BIM
- Visual Intelligence
website: https://www.openspace.ai/
---
