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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/covariant/security/covariant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covariant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://covariant.ai
- group: other
  title: ''
  type: CovariantBrain
  url: https://covariant.ai/covariant-brain/
- group: other
  title: ''
  type: Research
  url: https://covariant.ai/research/
- group: company
  title: ''
  type: About
  url: https://covariant.ai/about-us/
- group: other
  title: ''
  type: Resources
  url: https://covariant.ai/resources/
- group: other
  title: ''
  type: AutomationSolutions
  url: https://covariant.ai/resources/automation-solutions/
- group: company
  title: ''
  type: Blog
  url: https://covariant.ai/resources/blog/
- group: other
  title: ''
  type: Insights
  url: https://covariant.ai/insights/
- group: other
  title: ''
  type: GoodsToPersonPicking
  url: https://covariant.ai/robotic-goods-to-person-picking/
- group: other
  title: ''
  type: Depalletization
  url: https://covariant.ai/robotic-depalletization/
- group: other
  title: ''
  type: RFM1Announcement
  url: https://covariant.ai/covariant-introduces-rfm-1-to-give-robots-the-human-like-ability-to-reason/
- group: company
  title: ''
  type: KNAPPPartnership
  url: https://covariant.ai/knapp-and-covariant-extend-their-success-story/
- group: operate
  title: ''
  type: Contact
  url: https://covariant.ai/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/covariantai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CovariantAI
- group: other
  title: ''
  type: Medium
  url: https://medium.com/covariant-ai
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Covariant_(company)
- group: company
  title: ''
  type: CrunchbasePieterAbbeel
  url: https://www.crunchbase.com/person/pieter-abbeel
- group: company
  title: ''
  type: AmazonLicensingNews
  url: https://www.geekwire.com/2024/amazon-hires-covariant-founders-inks-licensing-deal-with-robotics-ai-startup-in-latest-reverse-acquihire-deal/
created: '2026-05-24'
description: Covariant is an Emeryville, California warehouse-robotics AI company founded in 2017 (originally as Embodied Intelligence) by UC Berkeley professor Pieter Abbeel and his former students Peter Chen, Rocky Duan, and Tianhao Zhang. The company builds the Covariant Brain, a universal AI platform that enables industrial picking robots to handle virtually any SKU regardless of shape, size, or packaging, and in March 2024 it introduced RFM-1 (Robotics Foundation Model 1), an 8-billion-parameter multimodal transformer trained on text, images, video, robot actions, and numerical sensor readings to give robots human-like reasoning over the physical world. Covariant ships AI-powered solutions for order picking, sortation, item induction, kitting, depalletization, and goods-to-person workflows, delivered through long-running integration partnerships with KNAPP (Pick-it-Easy Robot, since 2020) and ABB (warehouse robotics, since 2020), as well as deployments with retailers and logistics providers
  worldwide. In August 2024, Amazon announced a non-exclusive license to Covariant's robotic foundation models and hired its three co-founders along with roughly a quarter of its workforce in a reverse-acquihire arrangement; Covariant continues to operate independently under COO-turned-CEO Ted Stinson and co-founder Tianhao Zhang. The Covariant Brain and RFM-1 are proprietary, deployed on-premise on partner robotics hardware, and the company has no public developer API, SDK, open-source release, or third-party developer program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/covariant.png
jsonld:
- class_count: 5
  name: Covariant Context
  property_count: 19
  slug: covariant-context
layout: provider
modified: '2026-05-24'
name: Covariant
nav: Providers
network: true
overview: 'Covariant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Warehouse Robotics, Warehouse Automation, Industrial Robotics, and AI Robotics.


  The Covariant catalog on APIs.io includes 1 JSON-LD context.


  Covariant''s developer surface includes engineering blog and 19 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 17.9
      score: 4.9
      weight: 0.15
    base: 9.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.25
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 4.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/covariant/covariant-2026-06-20T175114.png
security:
- kind: domain-security
  name: Covariant Domain Security
  slug: covariant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: covariant
tags:
- Robotics
- Warehouse Robotics
- Warehouse Automation
- Industrial Robotics
- AI Robotics
- Embodied AI
- Foundation Models
- Robotics Foundation Model
- RFM-1
- Covariant Brain
- Picking Robots
- Depalletization
- Sortation
- Goods-to-Person
- Logistics
- Supply Chain
- Manufacturing
website: https://covariant.ai
---
