---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://leap.us'', ''status'': 301, ''note'': ''declared website redirects to https://www.leaplegalsoftware.com/us/ — a different registrable domain (leap.us -> leaplegalsoftware.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: false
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
  score: 0.0
  scored_at: '2026-11-28'
api_count: 5
apis:
- description: Modeled matter and contact/client management surface that third-party Marketplace apps integrate against - matters (number, title, practice area, status, responsible attorney), contacts/clients (indiv
  name: LEAP Matters & Contacts API
  provenance: modeled
  slug: leap-matters-contacts-api
- description: Modeled time recording, invoicing, and billing surface, evidenced by LEAP's own marketed "automatic timekeeping" and "multiple billing and payment options" features and by production Marketplace integ
  name: LEAP Time & Billing API
  provenance: modeled
  slug: leap-time-billing-api
- description: Modeled trust ledger surface (receipts, disbursements, transfers, balances) reflecting LEAP's marketed legal/trust accounting functionality, a core, heavily regulated feature of the practice managemen
  name: LEAP Trust Accounting API
  provenance: modeled
  slug: leap-trust-accounting-api
- description: Modeled document metadata and automation surface - LEAP's core "automated legal documents" and court-form assembly capability, tightly coupled to Microsoft 365. Marketplace developers demonstrate docu
  name: LEAP Documents API
  provenance: modeled
  slug: leap-documents-api
- description: Modeled calendar/diary and appointment-scheduling surface, evidenced by production Marketplace scheduling integrations (e.g. LawTap) and Microsoft 365 calendar integration. No public endpoint list, ba
  name: LEAP Calendar API
  provenance: modeled
  slug: leap-calendar-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/leap-legal/security/leap-legal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leap-legal-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/leap-legal-software-usa
- group: company
  title: ''
  type: Website
  url: https://leap.us
- group: docs
  title: ''
  type: Documentation
  url: https://developer.leap.build/
- group: commercial
  href: https://artifacts.apis.io/leap-legal/plans/leap-legal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leap-legal-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://leaplegalsoftware.com/us/blog/
created: '2026-07-04'
description: LEAP is cloud-based legal practice management software for law firms, covering matter and contact management, document automation and court forms, time recording, billing, and trust accounting, tightly integrated with Microsoft 365. LEAP operates a LEAP Developer Console and LEAP Marketplace (developer.leap.build / console.leap.build) through which approved third-party developers build REST-based integrations (an "API Reference" is versioned there, e.g. v1.0.4, v1.0.5), but the technical reference - endpoint paths, base URL, and authentication schema - sits behind developer registration and an app review process rather than a public, self-serve API reference. There is no publicly published OpenAPI document, public base URL, or anonymous API key signup. Existing Marketplace integrations (Xero, Zoom, InfoTrack, LawTap, and others) confirm the API surface is real and in production use, but its concrete shape is not publicly disclosed.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/leap-legal.png
layout: provider
modified: '2026-07-04'
name: LEAP
nav: Providers
network: true
overview: 'LEAP is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Legal Tech, Practice Management, Legal Accounting, and Trust Accounting.


  LEAP''s developer surface includes documentation, engineering blog, and 4 more developer resources.'
plans:
- name: LEAP Plans Pricing
  plan_count: 2
  slug: leap-legal-plans-pricing
random_paper: 18
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.33
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leap-legal/leap-legal-2026-07-25T224746.png
security:
- kind: domain-security
  name: LEAP Domain Security
  slug: leap-legal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leap-legal
tags:
- Legal
- Legal Tech
- Practice Management
- Legal Accounting
- Trust Accounting
- Document Automation
website: https://leap.us
---
