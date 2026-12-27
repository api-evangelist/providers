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
api_count: 2
apis:
- description: ASTM Compass is the subscription digital library and workflow platform that delivers ASTM standards alongside third-party publisher content (AASHTO, API, BSI, etc.), books, journals, papers, and video
  name: ASTM Compass
  slug: astm-compass
- description: ASTM SpecBuilder is a tool for assembling, packaging, and delivering customized digital collections of ASTM standards content for enterprise teams and educational programs. It is positioned as part of
  name: ASTM SpecBuilder
  slug: astm-specbuilder
artifact_total: 35
common:
- group: auth
  href: https://artifacts.apis.io/astm-international/security/astm-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astm-international-domain-security.yml
- group: company
  title: ASTM International
  type: Website
  url: https://www.astm.org
- group: company
  title: About ASTM
  type: About
  url: https://www.astm.org/about
- group: other
  title: Governance
  type: Governance
  url: https://www.astm.org/about/governance.html
- group: other
  title: ASTM Store
  type: Store
  url: https://store.astm.org
- group: company
  title: ASTM News
  type: News
  url: https://www.astm.org/news
- group: operate
  title: ASTM Press Releases
  type: PressReleases
  url: https://www.astm.org/news/press-releases
- group: company
  title: Standardization News Magazine
  type: StandardizationNews
  url: https://sn.astm.org
- group: other
  title: Membership
  type: Membership
  url: https://www.astm.org/get-involved/membership
- group: other
  title: Technical Committees Landing
  type: TechnicalCommittees
  url: https://www.astm.org/get-involved/technical-committees
- group: other
  title: Full Committee List
  type: TechnicalCommitteesFullList
  url: https://www.astm.org/membership-participation/technical-committees/committee-all
- group: other
  title: Form and Style for ASTM Standards
  type: FormAndStyle
  url: https://www.astm.org/membership-participation/technical-committees/key-documents/form-and-style-for-astm-standards
- group: other
  title: Standards and Publications
  type: Standards
  url: https://store.astm.org/products-services/standards-and-publications/standards.html
- group: other
  title: Standards by Category
  type: StandardsByCategory
  url: https://store.astm.org/products-services/standards-and-publications/standards/standards-category-list.html
- group: other
  title: ASTM Compass Application
  type: ASTMCompass
  url: https://compass.astm.org
- group: build
  title: ASTM Digital Library
  type: DigitalLibrary
  url: https://www.astm.org/products-services/digital-library
- group: other
  title: Enterprise Solutions
  type: EnterpriseSolutions
  url: https://www.astm.org/standards-and-solutions/enterprise-solutions
- group: design
  title: Proficiency Testing Programs
  type: ProficiencyTesting
  url: https://www.astm.org/products-services/proficiency-testing-programs
- group: learn
  title: Training Courses
  type: TrainingCourses
  url: https://www.astm.org/products-services/training-courses
- group: other
  title: ASTM AM Center of Excellence
  type: AdditiveManufacturingCoE
  url: https://amcoe.org
- group: company
  title: ASTM International on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/astm-international
- group: learn
  title: ASTM International on YouTube
  type: YouTube
  url: https://www.youtube.com/user/ASTMIntl
- group: other
  title: ''
  type: ScaleNumbers
  url: ''
- group: other
  title: ''
  type: NotableAbsences
  url: ''
created: '2026-05-23'
description: ASTM International is one of the world's largest voluntary standards development organizations, founded in 1898. ASTM publishes more than 13,000 globally recognized consensus standards across 150+ technical committees and 2,100+ subcommittees, developed by 30,000+ volunteer members from 140+ countries. ASTM standards span ferrous and nonferrous metals, cement and concrete, petroleum, plastics, textiles, additive manufacturing, medical devices, consumer products, unmanned aircraft, artificial intelligence in manufacturing, and dozens of other domains. Standards are delivered through the ASTM Compass platform, ASTM Digital Library, ASTM SpecBuilder, and through publisher and reseller channels. ASTM does not publish a public REST API for its catalog; integration with Compass is via SAML SSO, Shibboleth, OpenAthens, and IP authentication.
examples:
- key_count: 11
  name: Astm Compass Subscription Example
  slug: astm-compass-subscription-example
- key_count: 19
  name: Astm Standard C150 Example
  slug: astm-standard-c150-example
- key_count: 18
  name: Astm Standard E8 Example
  slug: astm-standard-e8-example
- key_count: 18
  name: Astm Standard F3001 Example
  slug: astm-standard-f3001-example
- key_count: 9
  name: Astm Technical Committee C01 Example
  slug: astm-technical-committee-c01-example
- key_count: 11
  name: Astm Technical Committee F42 Example
  slug: astm-technical-committee-f42-example
features:
- description: ASTM develops voluntary, consensus-based standards through 150+ technical committees and 2,100+ subcommittees made up of 30,000+ volunteer members from 140+ countries.
  name: Consensus Standards Development
- description: ASTM's Form and Style defines six standard types — Test Method, Specification, Practice, Guide, Classification, and Terminology — each with prescribed scope and authoring conventions.
  name: Six Normative Document Types
- description: 'Standards carry a letter-prefix designation tied to the committee that owns them: A (ferrous metals), B (nonferrous metals), C (cementitious/ceramic/concrete/masonry), D (miscellaneous materials), E (miscellaneous subjects), F (end-use materials and products), G (corrosion/weathering/degradation), and J (joint committees with other SDOs).'
  name: Committee Designation System
- description: Subscription digital library delivering 13,000+ standards plus 1,500+ books and 47,000+ papers, with redlines, change alerts, annotations, Compass Points metadata, and SAML SSO integration.
  name: ASTM Compass Platform
- description: ASTM standards are referenced in regulations and procurement in 150+ countries through Memoranda of Understanding with national standards bodies and government agencies.
  name: International Recognition
- description: 25+ interlaboratory proficiency testing programs for petroleum, cement, plastics, and other materials with statistical benchmarking.
  name: Proficiency Testing Programs
- description: ISO/IEC 17024-aligned personnel certification programs in additive manufacturing, cannabis, cement, and other technical domains.
  name: Personnel Certification
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/astm-international.png
integrations:
- description: ASTM Compass supports any SAML-based SSO connection for enterprise identity providers; provisioning is configured by ASTM on the production environment.
  name: SAML 2.0 Single Sign-On
- description: Compass accepts Shibboleth federated identity without configuration on the customer side.
  name: Shibboleth
- description: Compass accepts OpenAthens federated identity, common in university and library deployments.
  name: OpenAthens
- description: Enterprise and library subscribers can authenticate users by IP range without per-user provisioning.
  name: IP-Range Authentication
- description: Customer implementations include Okta-based SSO (for example, Virginia DOT) for one-click access to Compass.
  name: Okta and Other IdPs
- description: Compass aggregates third-party standards from AASHTO, API, BSI, and other publishers behind the same subscription and identity layer.
  name: Third-Party Publisher Content
json_schemas:
- name: ASTM Compass Subscription
  property_count: 11
  slug: astm-compass-subscription
- name: ASTM Standard
  property_count: 20
  slug: astm-standard
- name: ASTM Technical Committee
  property_count: 14
  slug: astm-technical-committee
json_structures:
- name: Astm Standard Structure
  property_count: 17
  slug: astm-standard-structure
- name: Astm Technical Committee Structure
  property_count: 14
  slug: astm-technical-committee-structure
jsonld:
- class_count: 26
  name: Astm International Context
  property_count: 13
  slug: astm-international-context
layout: provider
modified: '2026-07-25'
name: ASTM International
nav: Providers
network: true
overview: 'ASTM International is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Standards, Standards Development Organization, Consensus Standards, Technical Committees, and Materials Testing.


  The ASTM International catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ASTM International''s developer surface includes product news, YouTube channel, and 20 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ASTM International — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: astm-international-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astm-international/astm-international-2026-10-11T180721.png
security:
- kind: domain-security
  name: ASTM International Domain Security
  slug: astm-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astm-international
tags:
- Standards
- Standards Development Organization
- Consensus Standards
- Technical Committees
- Materials Testing
- Specification
- Test Methods
- Certification
- Voluntary Standards
- International
use_cases:
- description: Engineers and procurement teams cite ASTM designations (for example ASTM A36 structural steel or ASTM C150 portland cement) in purchasing contracts to define acceptance criteria.
  name: Procurement and Specification
- description: Government agencies and regulators incorporate ASTM standards by reference into building codes, safety regulations, and product conformity requirements.
  name: Regulatory Compliance
- description: Testing laboratories run ASTM Test Method standards to produce legally defensible measurements of material properties and product performance.
  name: Laboratory Test Methods
- description: Compliance teams subscribe to ASTM Compass change alerts to track new editions, withdrawals, and redlined revisions of standards they depend on.
  name: Standards Surveillance
- description: F42 standards (additive manufacturing) and the ASTM AM Center of Excellence provide qualification frameworks for aerospace, medical, and defense AM applications.
  name: Additive Manufacturing Qualification
- description: Committee D37 (Cannabis) provides standards for quality, testing, and product specifications adopted by cannabis regulators in the US, Canada, and other jurisdictions.
  name: Cannabis Industry Standards
website: https://www.astm.org
---
